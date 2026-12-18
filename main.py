import wave
import math

WAVE_FILE_HEADER_SIZE = 44
NUMBER_OF_SLICES = 16

class audioSlicer:
    def __init__(self, file_path = ''):
        super().__init__()
        self.file_path = file_path

        self.audio_file_original = wave.open(self.file_path, 'rb')
        self.audio_original_parameters = self.audio_file_original.getparams()
        self.frames_total_number = self.audio_file_original.getnframes()
        self.data_frames_total_number = self.frames_total_number - WAVE_FILE_HEADER_SIZE
        self.header_frames = self.audio_file_original.readframes(WAVE_FILE_HEADER_SIZE)
    
    def getFileName(self, file_path):
        return file_path.split('.')[0]

    def getFrameStep(self, x):
        return (1 / x) * 100

    def slice(self, amount):
        data_frames_per_slice = self.data_frames_total_number // amount

        for slice in range(amount):
            self.audio_file_altered = wave.open(f'{self.getFileName(self.file_path)}_slice_{slice + 1}.wav', 'wb')
            self.audio_file_altered.setparams(self.audio_original_parameters)
            self.audio_file_altered.writeframes(self.header_frames)

            for i in range(data_frames_per_slice):
                frame = self.audio_file_original.readframes(1)
                self.audio_file_altered.writeframes(frame)
            self.audio_file_altered.close()

    def setSpeedPercentage(self, factor):       
        self.audio_file_altered = wave.open(f'{self.getFileName(self.file_path)}_{factor}%.wav', 'wb')
        self.audio_file_altered.setparams(self.audio_original_parameters)
        self.audio_file_altered.writeframes(self.header_frames)

        if factor < 100:
            self.slowDown(factor)
        elif factor > 100:
            self.speedUp(factor)
        self.audio_file_altered.close()

    def speedUp(self, factor):
        factor -= 100
        frame_step = self.getFrameStep(factor)
        frame_counter = 0.0

        for i in range(self.data_frames_total_number):
            frame = self.audio_file_original.readframes(1)
            if frame_counter >= frame_step:
                frame_counter = frame_counter % frame_step
            else:
                self.audio_file_altered.writeframes(frame)
                frame_counter += 1.0

    def slowDown(self, factor):
        frame_step = self.getFrameStep(factor)
        frame_counter = 0.0

        for i in range(self.data_frames_total_number):
            frame = self.audio_file_original.readframes(1)
            if frame_counter >= frame_step:
                frame_counter = frame_counter % frame_step
            else:
                self.audio_file_altered.writeframes(frame)
                self.audio_file_altered.writeframes(frame)
                frame_counter += 1.0

if __name__ == "__main__":
    print("Start")
    original_sample = audioSlicer(file_path = 'action.wav')
    #original_sample.setSpeedPercentage(177.2)
    original_sample.slice(5)
    print("End")

    original_sample.audio_file_original.close()