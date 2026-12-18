a python script for automatically slicing and exporting a wave file into equally sized wave files

currently working functions are:

* setSpeedPercentage()
    either slows down or speeds up the audio file

    arguments:
        float factor: speed in percentag (100% = original speed)

* slice()
    cuts the audio file into equally sized files and exports them

    arguments:
        int amount: number of slices