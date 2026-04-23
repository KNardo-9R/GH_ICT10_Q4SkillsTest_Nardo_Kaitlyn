    from pyscript import display, document 
    import numpy as np # alias is np 
    import logging 
    logging.getLogger('matplotlib').setLevel(logging.ERROR) # to remove error popup
    import matplotlib.pyplot as plt

    # removing the font cache message 
    plt.figure()
    plt.plot([0,1], [0,1])
    plt.close()

    # dictionary for attendance 
    attendance = {
        "Monday": 0,
        "Tuesday": 0,
        "Wednesday": 0,
        "Thursday": 0,
        "Friday": 0
    }


    def clicked(e): # when button is clicked
        plt.clf() # clears graph 
        day_p = document.getElementById("day_picked").value # gets value
        numberinput = document.getElementById("absences_input").value # gets value 
        if not numberinput:
            return # to not have an error if there is no input
        absences_p = int(numberinput) 

        attendance[day_p] = absences_p # for updating the graph 

        attendance_graph = plt.plot(attendance.keys(), attendance.values()) # getting the keys and values from the dictionary 
        # displaying the graph 
        plt.show()
        plt.title('Student Attendance (Absences)')
        plt.xlabel('Days')
        plt.ylabel('Absences')