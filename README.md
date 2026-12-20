a python script for automatically slicing and exporting a wave file into equally sized wave files

relevant working functions are:

* setSpeedPercentage()
    either slows down or speeds up the audio file

    arguments:
        float factor: speed in percentag (100% = original speed)

* slice()
    cuts the audio file into equally sized files and exports them

    arguments:
        int amount: number of slices

* getDuration()
    returns the audio file's duration in seconds

* getBpm()
    returns number of beats per minute

    arguments:
        int tab_number: number of tabs in the sample

* getStretchRatio()
    returns the ratio needed to stretch the sample to the desired bpm

    arguments:
        float / int start_bpm: bpm of the original sample
        float / int goal_bpm: bpm the sample should be stretched to