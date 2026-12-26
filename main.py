import wave
import os

WAVE_FILE_HEADER_SIZE = 11
NUMBER_OF_SLICES = 16

class audioSlicer:
    def __init__(self, file_path = ''):
        super().__init__()
        self.file_path = file_path

        self.audio_file_original = wave.open(self.file_path, 'rb')
        self.audio_original_parameters = self.audio_file_original.getparams()
        print(self.audio_original_parameters)
        self.frames_total_number = self.audio_file_original.getnframes()
        self.data_frames_total_number = self.frames_total_number - WAVE_FILE_HEADER_SIZE
        self.header_frames = self.audio_file_original.readframes(WAVE_FILE_HEADER_SIZE)
        self.location = os.getcwd()

    def loopThroughData(self):
        for i in range(self.data_frames_total_number):
            frame = self.audio_file_original.readframes(1)
            print(frame)
    
    def getFileName(self):
        return self.file_path.split('.')[0]

    def getFrameStep(self, x):
        return (1 / x) * 100

    def slice(self, amount):
        data_frames_per_slice = self.data_frames_total_number // amount

        folder_location = f"{self.location}/{self.getFileName()}"
        try: os.mkdir(folder_location)
        except: pass

        for slice in range(amount):
            self.audio_file_altered = wave.open(f'{folder_location}/{self.getFileName()}_slice_{slice + 1}.wav', 'wb')
            self.audio_file_altered.setparams(self.audio_original_parameters)
            self.audio_file_altered.writeframes(self.header_frames)

            for i in range(data_frames_per_slice):
                frame = self.audio_file_original.readframes(1)
                self.audio_file_altered.writeframes(frame)
            self.audio_file_altered.close()

    def setSpeedPercentage(self, factor):       
        self.audio_file_altered = wave.open(f'{self.getFileName()}_{format(factor, '.2f')}%.wav', 'wb')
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

    def getDuration(self):
        return self.audio_file_original.getnframes() / self.audio_file_original.getframerate()

    def getBpm(self, tab_number = 2):
        return 60 / (self.getDuration() / (tab_number * 4))

    def getStretchRatio(self, start_bpm, goal_bpm):
        return goal_bpm / (start_bpm * 0.01)

if __name__ == "__main__":
    print("Start")

    #original_sample = audioSlicer(file_path = "cw_amen12_137.wav")
    original_sample = audioSlicer(file_path = "cw_amen04_170.wav")
    #original_sample.loopThroughData()
    #original_sample.setSpeedPercentage(77.2)

    """stretch sample of unknown bpm"""
    #original_sample.setSpeedPercentage(original_sample.getStretchRatio(original_sample.getBpm(2), goal_bpm = 177))
    #original_sample.setSpeedPercentage(original_sample.getStretchRatio(original_sample.getBpm(2), goal_bpm = 178))
    original_sample.setSpeedPercentage(original_sample.getStretchRatio(start_bpm=170, goal_bpm = 138))


    """slice sample into 16 sub-samples"""
    #original_sample.slice(16)

    #print(original_sample.audio_file_original.getparams())
    #print(original_sample.calculateBpm())
    #print(original_sample.getStretchRatio(start_bpm = original_sample.calculateBpm(), goal_bpm = 200))
    print("End")

    original_sample.audio_file_original.close()

