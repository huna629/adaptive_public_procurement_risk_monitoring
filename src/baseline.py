def threshold_detector(df):
    return (df["delay_rate"]>0.35).astype(int)
