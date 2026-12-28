def battery_bars(percent):
    # Your code here
    
    num_of_sharps=percent//20
    num_of_dots=5-num_of_sharps
    batterycell=f"[{"#"*num_of_sharps}{"."*num_of_dots}]"
    return batterycell
    pass