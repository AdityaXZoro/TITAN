# media/audio_thread.py
import numpy as np
import pyaudio
from PySide6.QtCore import QThread, Signal


class AudioCaptureThread(QThread):
    """Smooth audio crawler that captures internal loopback audio without jitter."""
    audio_data_ready = Signal(list)

    def __init__(self, num_bars: int = 20) -> None:
        super().__init__()
        self.num_bars = num_bars
        self.is_running = True
        self.chunk_size = 1024
        self.rate = 44100

        self.pa = pyaudio.PyAudio()
        self.stream = None

        # --- SMOOTHING MEMORY & SENSITIVITY VARIABLES ---
        self.previous_heights = [5.0] * num_bars
        self.smoothing_factor = 0.35  # Lower = smoother/slower, Higher = snappier
        self.sensitivity_damper = 0.65  # Lower = less sensitive to room noise

    def get_loopback_device_index(self) -> int:
        """Finds the default Windows WASAPI loopback device for internal audio."""
        try:
            # Check for Windows WASAPI architecture host API
            wasapi_info = None
            for i in range(self.pa.get_host_api_count()):
                api_info = self.pa.get_host_api_info_by_index(i)
                if "WASAPI" in api_info.get("name", ""):
                    wasapi_info = api_info
                    break

            if wasapi_info:
                default_output_index = wasapi_info.get("defaultOutputDevice")
                if default_output_index is not None and default_output_index >= 0:
                    out_dev = self.pa.get_device_info_by_index(default_output_index)
                    # Loop back through input structures to bind output audio streams
                    for i in range(self.pa.get_device_count()):
                        dev = self.pa.get_device_info_by_index(i)
                        if dev["hostApi"] == wasapi_info["index"] and dev["maxInputChannels"] > 0:
                            if out_dev["name"] in dev["name"]:
                                return i
        except Exception as e:
            print(f"[AUDIO LAYER] WASAPI loopback scan exception: {e}")
        return -1  # Fallback to standard system default if not found

    def run(self) -> None:
        device_idx = self.get_loopback_device_index()

        try:
            if device_idx != -1:
                # Windows WASAPI Loopback initialization
                dev_info = self.pa.get_device_info_by_index(device_idx)
                self.stream = self.pa.open(
                    format=pyaudio.paInt16,
                    channels=int(dev_info["maxInputChannels"]),
                    rate=int(dev_info["defaultSampleRate"]),
                    input=True,
                    input_device_index=device_idx,
                    frames_per_buffer=self.chunk_size
                )
                print(f"[TITAN AUDIO] Successfully hooked into system loopback: {dev_info['name']}")
            else:
                # Standard microphone fallback
                self.stream = self.pa.open(
                    format=pyaudio.paInt16,
                    channels=1,
                    rate=self.rate,
                    input=True,
                    frames_per_buffer=self.chunk_size
                )
                print("[TITAN AUDIO] WASAPI Loopback unavailable. Falling back to default Mic device.")
        except Exception as e:
            print(f"[AUDIO CORE ERROR] Hardware binding failure: {e}")
            self.is_running = False

        while self.is_running:
            try:
                raw_data = self.stream.read(self.chunk_size, exception_on_overflow=False)
                samples = np.frombuffer(raw_data, dtype=np.int16)

                # FFT processing pass
                fft_data = np.abs(np.fft.rfft(samples))
                bands = np.array_split(fft_data, self.num_bars)

                current_frame_heights = []
                for i, band in enumerate(bands):
                    # Calculate volume matrix signals and apply our sensitivity damper
                    val = int((np.mean(band) / 80) * self.sensitivity_damper) if len(band) > 0 else 0
                    target_height = max(5, min(val, 100))

                    # --- LINEAR INTERPOLATION SMOOTHING FORMULA ---
                    old_height = self.previous_heights[i]
                    smoothed_height = old_height + self.smoothing_factor * (target_height - old_height)

                    self.previous_heights[i] = smoothed_height
                    current_frame_heights.append(int(smoothed_height))

                self.audio_data_ready.emit(current_frame_heights)

            except Exception:
                break

            self.msleep(20)  # Bumped up to ~50FPS for ultra-fluid movement

    def stop(self) -> None:
        self.is_running = False
        if self.stream:
            try:
                self.stream.stop_stream()
                self.stream.close()
            except Exception:
                pass
        self.pa.terminate()
        self.wait()