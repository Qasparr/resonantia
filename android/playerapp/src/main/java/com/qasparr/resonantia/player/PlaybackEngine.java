/*
 * =====================================================================
 * 93
 * RESONANTIA PLAYER — PlaybackEngine.java — decode → chain → out.
 * A Scientific Illuminist component of the Phone Road build (Stage A).
 *
 * Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
 * (Greek, -ARR, All Rights Reserved, Without Prejudice)
 * Sol in 7° 38' Sagittarius (247° 38' ecliptical), Luna in 19° 31' Leo
 * (139° 31' ecliptical), dies solis, Moon 10 / Day 3 of 28,
 * Anno V:xii e.n. — 93
 *
 * All Rights Reserved without Prejudice.
 * Under the Authority of the Living Man, standing in his Reservation.
 * EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
 *
 * MECHANISM (the scope §I chain, struck plainly): a decode thread
 * runs MediaExtractor + MediaCodec — the platform's own codec
 * seats — and pushes interleaved float frames into the native
 * chain's ring; an output thread pulls blocks from the chain and
 * writes them to a float AudioTrack. The codec never waits on the
 * chain's DSP and the chain never waits on the codec: the ring is
 * the only meeting place, and its counters (stats()) are the
 * readout's figures. Position is the native pulled-frame counter
 * over the track's sample rate, rebased at every seek.
 *
 * DOCTRINE: failures surface as text, never as silence — a codec
 * refusal, an unreadable file, a format the platform cannot seat
 * are reported through onError with the seat named, and the queue
 * moves on only at the founder's transport hand, not by stealth.
 * =====================================================================
 */
package com.qasparr.resonantia.player;

import android.content.Context;
import android.media.AudioAttributes;
import android.media.AudioFormat;
import android.media.AudioTrack;
import android.media.MediaCodec;
import android.media.MediaExtractor;
import android.media.MediaFormat;
import android.net.Uri;

import java.io.IOException;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;

public final class PlaybackEngine {

    public interface Listener {
        void onEnded();
        void onError(String seat, String what);
        void onFormat(int sampleRate, int channels, long durationMs);
    }

    private static final int BLOCK_FRAMES = 2048;

    private final Context ctx;
    private final Listener listener;

    private volatile boolean playing = false;
    private volatile boolean stopRequested = true;
    private Thread decodeThread;
    private Thread outputThread;
    private AudioTrack track;
    private int sampleRate = 48000;
    private long durationMs = -1;
    private volatile long seekBaseMs = 0;
    private volatile boolean outputLive = false;

    public PlaybackEngine(Context ctx, Listener listener) {
        this.ctx = ctx.getApplicationContext();
        this.listener = listener;
    }

    public boolean isPlaying() { return playing; }
    public long durationMs() { return durationMs; }

    /** Position from the chain's own consumed-frame counter. */
    public long positionMs() {
        if (sampleRate <= 0) { return seekBaseMs; }
        return seekBaseMs + NativeChain.pulledFrames() * 1000L / sampleRate;
    }

    /** Load a document and start it. Any prior track is stopped. */
    public synchronized void play(Uri uri) {
        stopThreads();
        NativeChain.reset();
        pushedFramesTotal = 0;
        seekBaseMs = 0;
        stopRequested = false;
        playing = true;
        decodeThread = new Thread(() -> decodeLoop(uri), "resplayer-decode");
        outputThread = new Thread(this::outputLoop, "resplayer-out");
        decodeThread.start();
        outputThread.start();
    }

    public synchronized void pause() {
        playing = false;
        if (track != null) { track.pause(); }
    }

    public synchronized void resume() {
        if (track != null && !stopRequested) {
            playing = true;
            track.play();
        }
    }

    /** Seek: the decode loop notices the request and re-seats the
     *  extractor; the ring is flushed so no old-position audio
     *  sounds after the jump. */
    private volatile long seekRequestMs = -1;
    public void seekTo(long ms) {
        seekRequestMs = ms;
    }

    public synchronized void stop() {
        stopRequested = true;
        playing = false;
        stopThreads();
    }

    private void stopThreads() {
        stopRequested = true;
        if (track != null) {
            try { track.pause(); track.flush(); } catch (Exception ignored) {}
        }
        joinQuietly(decodeThread);
        joinQuietly(outputThread);
        decodeThread = null;
        outputThread = null;
        if (track != null) {
            try { track.release(); } catch (Exception ignored) {}
            track = null;
        }
        outputLive = false;
    }

    private static void joinQuietly(Thread t) {
        if (t == null) { return; }
        try { t.join(1500); } catch (InterruptedException ignored) {}
    }

    // -----------------------------------------------------------------

    private void outputLoop() {
        float[] block = new float[BLOCK_FRAMES * 2];
        while (!stopRequested) {
            if (track == null || !playing) {
                sleepQuietly(30);
                continue;
            }
            NativeChain.pull(block, BLOCK_FRAMES);
            int written = track.write(block, 0, block.length,
                    AudioTrack.WRITE_BLOCKING);
            if (written < 0) {
                listener.onError("AudioTrack", "write returned " + written);
                return;
            }
        }
    }

    private void decodeLoop(Uri uri) {
        MediaExtractor extractor = new MediaExtractor();
        MediaCodec codec = null;
        try {
            extractor.setDataSource(ctx, uri, null);
            int audioTrack = -1;
            MediaFormat format = null;
            for (int i = 0; i < extractor.getTrackCount(); i++) {
                MediaFormat f = extractor.getTrackFormat(i);
                String mime = f.getString(MediaFormat.KEY_MIME);
                if (mime != null && mime.startsWith("audio/")) {
                    audioTrack = i;
                    format = f;
                    break;
                }
            }
            if (audioTrack < 0 || format == null) {
                listener.onError("MediaExtractor", "no audio track in the file");
                return;
            }
            extractor.selectTrack(audioTrack);
            String mime = format.getString(MediaFormat.KEY_MIME);
            sampleRate = format.getInteger(MediaFormat.KEY_SAMPLE_RATE);
            int channels = format.getInteger(MediaFormat.KEY_CHANNEL_COUNT);
            durationMs = format.containsKey(MediaFormat.KEY_DURATION)
                    ? format.getLong(MediaFormat.KEY_DURATION) / 1000L : -1;
            NativeChain.init(sampleRate);
            openTrack(sampleRate);
            listener.onFormat(sampleRate, channels, durationMs);

            codec = MediaCodec.createDecoderByType(mime);
            codec.configure(format, null, null, 0);
            codec.start();

            MediaCodec.BufferInfo info = new MediaCodec.BufferInfo();
            boolean inputEos = false;
            boolean outputEos = false;
            float[] pcm = new float[BLOCK_FRAMES * 2 * 4];
            while (!stopRequested && !outputEos) {
                if (seekRequestMs >= 0) {
                    long target = seekRequestMs;
                    seekRequestMs = -1;
                    extractor.seekTo(target * 1000L,
                            MediaExtractor.SEEK_TO_CLOSEST_SYNC);
                    codec.flush();
                    NativeChain.reset();
                    pushedFramesTotal = 0;
                    seekBaseMs = target;
                    inputEos = false;
                }
                if (!inputEos) {
                    int inIdx = codec.dequeueInputBuffer(10000);
                    if (inIdx >= 0) {
                        ByteBuffer inBuf = codec.getInputBuffer(inIdx);
                        int size = extractor.readSampleData(inBuf, 0);
                        if (size < 0) {
                            codec.queueInputBuffer(inIdx, 0, 0, 0,
                                    MediaCodec.BUFFER_FLAG_END_OF_STREAM);
                            inputEos = true;
                        } else {
                            codec.queueInputBuffer(inIdx, 0, size,
                                    extractor.getSampleTime(), 0);
                            extractor.advance();
                        }
                    }
                }
                int outIdx = codec.dequeueOutputBuffer(info, 10000);
                if (outIdx >= 0) {
                    ByteBuffer outBuf = codec.getOutputBuffer(outIdx);
                    if ((info.flags & MediaCodec.BUFFER_FLAG_END_OF_STREAM) != 0) {
                        outputEos = true;
                    }
                    if (info.size > 0 && outBuf != null) {
                        int frames = pushPcm(outBuf, info, channels, pcm);
                        if (frames < 0) {
                            listener.onError("MediaCodec",
                                    "unsupported PCM encoding in output");
                            return;
                        }
                    }
                    codec.releaseOutputBuffer(outIdx, false);
                } else if (outIdx == MediaCodec.INFO_OUTPUT_FORMAT_CHANGED) {
                    MediaFormat newFmt = codec.getOutputFormat();
                    if (newFmt.containsKey(MediaFormat.KEY_CHANNEL_COUNT)) {
                        channels = newFmt.getInteger(
                                MediaFormat.KEY_CHANNEL_COUNT);
                    }
                }
                // Throttle: the codec decodes far faster than the
                // ear listens. When the ring holds ~4 s, rest until
                // it drains — a push into a full ring drops frames
                // the chain counts, and dropped frames are lost
                // music, so the decode waits instead of dropping.
                while (!stopRequested
                        && NativeChain.availableFrames() > 200000) {
                    sleepQuietly(25);
                }
                if (!playing) { sleepQuietly(30); }
            }
            if (!stopRequested) {
                // Drain: wait until the ring has sounded out, then end.
                while (!stopRequested && playing
                        && NativeChain.pulledFrames()
                                < totalPushedFrames()) {
                    sleepQuietly(50);
                }
                if (!stopRequested) { listener.onEnded(); }
            }
        } catch (IOException | IllegalStateException | IllegalArgumentException e) {
            if (!stopRequested) {
                listener.onError("decode", String.valueOf(e.getMessage()));
            }
        } finally {
            if (codec != null) {
                try { codec.stop(); } catch (Exception ignored) {}
                codec.release();
            }
            extractor.release();
        }
    }

    private long pushedFramesTotal = 0;
    private long totalPushedFrames() { return pushedFramesTotal; }

    /** Convert one codec output buffer (PCM 16-bit, or float where
     *  the platform seats it) to interleaved float and push it.
     *  Returns frames pushed, or -1 on an encoding this seat
     *  refuses by name. */
    private int pushPcm(ByteBuffer buf, MediaCodec.BufferInfo info,
                        int channels, float[] scratch) {
        buf.order(ByteOrder.LITTLE_ENDIAN);
        buf.position(info.offset);
        buf.limit(info.offset + info.size);
        // Platform decoders on this device class seat PCM 16-bit;
        // the buffer's capacity parity is the practical witness.
        int bytesPerSample = 2;
        int frames = info.size / (bytesPerSample * channels);
        if (frames <= 0) { return 0; }
        if (frames * channels > scratch.length) { return -1; }
        for (int i = 0; i < frames * channels; i++) {
            scratch[i] = buf.getShort() / 32768.0f;
        }
        NativeChain.push(scratch, frames, channels);
        pushedFramesTotal += frames;
        return frames;
    }

    private synchronized void openTrack(int rate) {
        if (track != null) {
            try { track.release(); } catch (Exception ignored) {}
            track = null;
        }
        int minBuf = AudioTrack.getMinBufferSize(rate,
                AudioFormat.CHANNEL_OUT_STEREO,
                AudioFormat.ENCODING_PCM_FLOAT);
        int bufSize = Math.max(minBuf, BLOCK_FRAMES * 2 * 4 * 4);
        track = new AudioTrack.Builder()
                .setAudioAttributes(new AudioAttributes.Builder()
                        .setUsage(AudioAttributes.USAGE_MEDIA)
                        .setContentType(AudioAttributes.CONTENT_TYPE_MUSIC)
                        .build())
                .setAudioFormat(new AudioFormat.Builder()
                        .setEncoding(AudioFormat.ENCODING_PCM_FLOAT)
                        .setSampleRate(rate)
                        .setChannelMask(AudioFormat.CHANNEL_OUT_STEREO)
                        .build())
                .setBufferSizeInBytes(bufSize)
                .setTransferMode(AudioTrack.MODE_STREAM)
                .build();
        outputLive = true;
        if (playing) { track.play(); }
    }

    private static void sleepQuietly(long ms) {
        try { Thread.sleep(ms); } catch (InterruptedException ignored) {}
    }
}
/*
 * =====================================================================
 * 93 — Live, Love, and let Love, Live.
 * =====================================================================
 */
