from tkinter import Tk

from controller import Controller
from view import View
from PersistenceHandler import PersistenceHandler



root = Tk()

root.geometry("700x500")
root.title("Gui Application")

PersistenceHandler.initialize_database()
c = Controller()
v = View(root, c)
v.set_controller(c)
c.fetch_rows(v) # load all data into the view to start

root.mainloop()
PersistenceHandler.shut_down()

root.quit()
