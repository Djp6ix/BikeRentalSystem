# interacts with the backend of the bycycle app
# this is the frontend of the bycycle app

# 5 different pages:
# Main page: Buttons for New Ticket, Return Bike, Inventory, Reports
# New Ticket form: Enter customer info, select bike, enter planned rental hours
# Return Bike form: Enter ticket ID to close ticket and calculate fees
# Inventory: Add or edit bikes
# Reports: Show total active rentals and revenue


import tkinter
from tkinter import ttk

import sv_ttk

import rental_manager

root = tkinter.Tk()

# title
root.title("Bluegrass Bicycle Company - Bike Rental Ticket System")

# window size
root.geometry("1280x720") # 16:9 aspect ratio

root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)
root.rowconfigure(0, weight=1)

left_frame = ttk.Frame(root, width=640)
left_frame.pack(side="left", fill="y", expand=True)

right_frame = ttk.Frame(root, width=640)
right_frame.pack(side="right", fill="y", expand=True)

# initialize the rental manager
rental_backend = rental_manager.RentalManager()

# main page
def main_page():
    """
    Home page to navigate to other pages.
    """

    # create a frame for the main page
    main_frame = ttk.Frame(left_frame)
    main_frame.pack(fill="both", expand=True)
    root["bg"] = "#1e1e1e"
    main_frame.place(relx=0.5, rely=0.5, anchor="center")

    # create buttons for the main page
    new_ticket_button = ttk.Button(main_frame, text="New Ticket", command=lambda: clear_right_frame() or new_ticket_form(), width=32)
    new_ticket_button.pack(pady=10)

    return_bike_button = ttk.Button(main_frame, text="Return Bike", command=lambda: clear_right_frame() or return_bike_form(), width=32)
    return_bike_button.pack(pady=10)

    inventory_button = ttk.Button(main_frame, text="Inventory", command=lambda: clear_right_frame() or inventory_form(), width=32)
    inventory_button.pack(pady=10)

    reports_button = ttk.Button(main_frame, text="Reports", command=lambda: clear_right_frame() or reports_form(), width=32)
    reports_button.pack(pady=10)

    # prompt user to select a page

    txt_frame = ttk.Label(right_frame, text="Bike Rental Ticket System")
    txt_frame.pack(pady=10)

    txt_label = ttk.Label(txt_frame, text="Select a page to navigate to first.", width=64, anchor="center")
    txt_label.pack(pady=10)

def clear_right_frame():
    """
    Clear the right frame to navigate to a new page.
    """
    for widget in right_frame.winfo_children():
        widget.destroy()

def get_available_bike_list():
    """
    Get the list of bikes from the backend.
    """
    # call the backend API to get the list of bikes
    bike_list = rental_backend.list_available_bikes()
    print(bike_list)
    return bike_list

get_available_bike_list()
# new ticket form
def new_ticket_form():
    """
    Create a new ticket form for consumers, select bike and enter planned rental hours.
    """

    # create a frame for the new ticket form
    new_ticket_frame = ttk.Frame(right_frame)
    new_ticket_frame.pack(fill="both", expand=True)

    txt_label = ttk.Label(new_ticket_frame, text="New Ticket Form", width=64, anchor="center")
    txt_label.pack(pady=10)

    # create labels and entry fields for the new ticket form
    customer_name_label = ttk.Label(new_ticket_frame, text="Customer Name")
    customer_name_label.pack(pady=5)

    customer_name_entry = ttk.Entry(new_ticket_frame, width=64)
    customer_name_entry.pack(pady=5)

    bike_selection_label = ttk.Label(new_ticket_frame, text="Select Bike")
    bike_selection_label.pack(pady=5)

    #bike_selection_entry = ttk.Entry(new_ticket_frame, width=64)
    # bike_selection_entry.pack(pady=5)

    rental_hours_label = ttk.Label(new_ticket_frame, text="Planned Rental Hours")
    rental_hours_label.pack(pady=5)

    rental_hours_entry = ttk.Entry(new_ticket_frame, width=64)
    rental_hours_entry.pack(pady=5)

    # create a button to submit the new ticket form
    submit_button = ttk.Button(new_ticket_frame, text="Submit", command=submit_new_ticket)
    submit_button.pack(pady=10)

# return bike form
def return_bike_form():
    """
    Return a bike form to close the ticket and calculate fees.
    """

    # create a frame for the return bike form
    return_bike_frame = ttk.Frame(right_frame)
    return_bike_frame.pack(fill="both", expand=True)

    txt_label = ttk.Label(return_bike_frame, text="Return Bike Form", width=64, anchor="center")
    txt_label.pack(pady=10)

    # create labels and entry fields for the return bike form
    ticket_id_label = ttk.Label(return_bike_frame, text="Ticket ID")
    ticket_id_label.pack(pady=5)

    ticket_id_entry = ttk.Entry(return_bike_frame, width=64)
    ticket_id_entry.pack(pady=5)

    # create a button to submit the return bike form
    submit_button = ttk.Button(return_bike_frame, text="Submit", command=submit_return_bike)
    submit_button.pack(pady=10)

# inventory form
def inventory_form():
    """
    Inventory form to add or edit bikes.
    """

    # create a frame for the inventory form
    inventory_frame = ttk.Frame(right_frame)
    inventory_frame.pack(fill="both", expand=True)

    txt_label = ttk.Label(inventory_frame, text="Inventory Form", width=64, anchor="center")
    txt_label.pack(pady=10)

    # create labels and entry fields for the inventory form
    bike_id_label = ttk.Label(inventory_frame, text="Bike ID")
    bike_id_label.pack(pady=5)

    bike_id_entry = ttk.Entry(inventory_frame, width=64)
    bike_id_entry.pack(pady=5)

    bike_status_label = ttk.Label(inventory_frame, text="Bike Status")
    bike_status_label.pack(pady=5)

    bike_status_entry = ttk.Entry(inventory_frame, width=64)
    bike_status_entry.pack(pady=5)

    # create a button to submit the inventory form
    submit_button = ttk.Button(inventory_frame, text="Submit", command=submit_inventory)
    submit_button.pack(pady=10)

# reports form
def reports_form():
    """
    Reports form to show total active rentals and revenue.
    """

    # create a frame for the reports form
    reports_frame = ttk.Frame(right_frame)
    reports_frame.pack(fill="both", expand=True)

    txt_label = ttk.Label(reports_frame, text="Reports Form", width=64, anchor="center")
    txt_label.pack(pady=10)

    # create labels and entry fields for the reports form
    total_active_rentals_label = ttk.Label(reports_frame, text="Total Active Rentals")
    total_active_rentals_label.pack(pady=5)

    total_active_rentals_entry = ttk.Entry(reports_frame, width=64)
    total_active_rentals_entry.pack(pady=5)

    total_revenue_label = ttk.Label(reports_frame, text="Total Revenue")
    total_revenue_label.pack(pady=5)

    total_revenue_entry = ttk.Entry(reports_frame, width=64)
    total_revenue_entry.pack(pady=5)

    # create a button to submit the reports form
    submit_button = ttk.Button(reports_frame, text="Submit", command=submit_reports)
    submit_button.pack(pady=10)

# submit functions
def submit_new_ticket():
    """
    Submit the new ticket form.
    """
    print("new ticket")
    pass

def submit_return_bike():
    """
    Submit the return bike form.
    """
    print("return bike")
    pass

def submit_inventory():
    """
    Submit the inventory form.
    """
    print("inventory")
    pass

def submit_reports():
    """
    Submit the reports form.
    """
    print("reports")
    pass

# launch the app
sv_ttk.use_dark_theme(root)

if __name__ == "__main__":
    main_page()
    root.mainloop()

print("works")