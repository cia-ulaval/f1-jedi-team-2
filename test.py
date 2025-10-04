from libemg.gui import GUI
from libemg.data_handler import OnlineDataHandler
from libemg.streamers import myo_streamer
from libemg import streamers, data_handler, filtering, gui, emg_predictor, feature_extractor, utils
import time

# Create data handler and streamer
streamer, smm = streamers.sifi_biopoint_streamer(name='BioPoint_v1_3', 
                                                    ecg=True, 
                                                    imu=True, 
                                                    ppg=True, 
                                                    eda=True, 
                                                    emg=True,
                                                    filtering=True,
                                                    emg_notch_freq=60)
odh = OnlineDataHandler(smm)

training_ui = GUI(odh, width=700, height=700, gesture_height=300, gesture_width=300)
training_ui.download_gestures([1,2,3,4,5], "images/")
training_ui.start_gui()

while True:
    data = odh.get_data(2)
    print(data)
    time.sleep(1)