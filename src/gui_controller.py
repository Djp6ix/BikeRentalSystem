# interacts with the backend of the bycycle app
# this is the frontend of the bycycle app

# 5 different pages:
# Main page: Buttons for New Ticket, Return Bike, Inventory, Reports
# New Ticket form: Enter customer info, select bike, enter planned rental hours
# Return Bike form: Enter ticket ID to close ticket and calculate fees
# Inventory: Add or edit bikes
# Reports: Show total active rentals and revenue


from datetime import datetime
import random
import tkinter
from tkinter import ttk

import sv_ttk

import rental_manager
import customer
import bike
import math

# variables
delete_clicks = 0

root = tkinter.Tk()

# title
root.title("Bluegrass Bicycle Company - Bike Rental Ticket System")

# window size
APP_WIDTH = 1280
APP_HEIGHT = 720

root.geometry(f"{APP_WIDTH}x{APP_HEIGHT}")
root.minsize(APP_WIDTH, APP_HEIGHT)

root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)
root.rowconfigure(0, weight=1)
root.rowconfigure(1, weight=1)

left_frame = ttk.Frame(root, width=640, height=620)
left_frame.pack(side="left", fill="y", expand=True)

# for GUI responses
response_frame = ttk.Frame(root, width=2, height=80)
response_frame.pack(side="bottom", fill="x", expand=True)

invisible_text = ttk.Label(response_frame, text="", anchor="center")
invisible_text.pack(pady=10)

right_frame = ttk.Frame(root, width=640, height=620)
right_frame.pack(side="right", fill="y", expand=True)

# initialize the rental manager
rental_backend = rental_manager.RentalManager()



# main page
def main_page():
    """
    Home page to navigate to other pages.
    """
    clear_response()

    # create a frame for the main page
    main_frame = ttk.Frame(left_frame)
    main_frame.pack(fill="both", expand=True)
    root["bg"] = "#1e1e1e"
    main_frame.place(relx=0.5, rely=0.5, anchor="center")

    company_label = ttk.Label(main_frame, text="Bluegrass Bicycle Company", font=("Helvetica", 16))
    company_label.pack(pady=10)

    application_label = ttk.Label(main_frame, text="Bike Rental Ticket System", font=("Helvetica", 14))
    application_label.pack(pady=10)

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


def get_available_bike_list():
    """
    Get the list of bikes from the backend.
    """
    # call the backend API to get the list of bikes
    bike_list = rental_backend.list_available_bikes()
    return bike_list

get_available_bike_list()
# new ticket form
def new_ticket_form():
    """
    Create a new ticket form for consumers, select bike and enter planned rental hours.
    """
    clear_response()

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

    customer_phone_label = ttk.Label(new_ticket_frame, text="Customer Phone")
    customer_phone_label.pack(pady=5)

    customer_phone_entry = ttk.Entry(new_ticket_frame, width=64)
    customer_phone_entry.pack(pady=5)

    bike_selection_label = ttk.Label(new_ticket_frame, text="Select Bike")
    bike_selection_label.pack(pady=5)

    # dropdown for bike selection
    bike_list = get_available_bike_list()
    bike_options = [f"ID: {bike.id}, {bike.make} {bike.model}, Rate: ${bike.hourly_rate}/hr" for bike in bike_list]
    bike_selection_var = tkinter.StringVar()
    bike_selection_dropdown = ttk.Combobox(new_ticket_frame, textvariable=bike_selection_var, values=bike_options, width=62, state="readonly")
    bike_selection_dropdown.pack(pady=5)

    rental_hours_label = ttk.Label(new_ticket_frame, text="Planned Rental Hours")
    rental_hours_label.pack(pady=5)

    rental_hours_entry = ttk.Entry(new_ticket_frame, width=64)
    rental_hours_entry.pack(pady=5)

    # create a button to submit the new ticket form
    submit_button = ttk.Button(new_ticket_frame, text="Submit", command=lambda: submit_new_ticket(customer_name_entry, customer_phone_entry, bike_selection_var, rental_hours_entry))
    submit_button.pack(pady=10)

    # clear fields button
    clear_fields = ttk.Button(new_ticket_frame, text="Clear Fields", command=lambda: customer_name_entry.delete(0, 'end') or customer_phone_entry.delete(0, 'end') or rental_hours_entry.delete(0, 'end'))
    clear_fields.pack(pady=10)

# return bike form
def return_bike_form():
    """
    Return a bike form to close the ticket and calculate fees.
    """
    clear_response()

    # create a frame for the return bike form
    return_bike_frame = ttk.Frame(right_frame)
    return_bike_frame.pack(fill="both", expand=True)

    txt_label = ttk.Label(return_bike_frame, text="Return Bike Form", width=64, anchor="center")
    txt_label.pack(pady=10)

    txt_label_1 = ttk.Label(return_bike_frame, text="Enter Ticket ID to return bike", width=64, anchor="center")
    txt_label_1.pack(pady=10)

    # create labels and entry fields for the return bike form
    ticket_id_label = ttk.Label(return_bike_frame, text="Ticket ID")
    ticket_id_label.pack(pady=5)

    ticket_id_entry = ttk.Entry(return_bike_frame, width=64)
    ticket_id_entry.pack(pady=5)

    # alternative return fields could be customer name and phone number

    txt_label_2 = ttk.Label(return_bike_frame, text="OR Enter Customer Information", width=64, anchor="center")
    txt_label_2.pack(pady=10)

    customer_name_label = ttk.Label(return_bike_frame, text="Customer Name")
    customer_name_label.pack(pady=5)

    customer_name_entry = ttk.Entry(return_bike_frame, width=64)
    customer_name_entry.pack(pady=5)

    customer_phone_label = ttk.Label(return_bike_frame, text="Customer Phone")
    customer_phone_label.pack(pady=5)

    customer_phone_entry = ttk.Entry(return_bike_frame, width=64)
    customer_phone_entry.pack(pady=5)

    # create a button to submit the return bike form
    submit_button = ttk.Button(return_bike_frame, text="Submit", command=lambda: submit_return_bike(ticket_id_entry, customer_name_entry, customer_phone_entry))
    submit_button.pack(pady=10)

    # clear fields button
    clear_fields = ttk.Button(return_bike_frame, text="Clear Fields", command=lambda: ticket_id_entry.delete(0, 'end') or customer_name_entry.delete(0, 'end') or customer_phone_entry.delete(0, 'end'))
    clear_fields.pack(pady=10)

# inventory form
def inventory_form():
    """
    Inventory form to add or edit bikes.
    """
    clear_response()

    # create a frame for the inventory form
    inventory_frame = ttk.Frame(right_frame)
    inventory_frame.pack(fill="both", expand=True)

    txt_label = ttk.Label(inventory_frame, text="Inventory Form", width=64, anchor="center")
    txt_label.pack(pady=10)

    # view inventory button
    view_inventory_button = ttk.Button(inventory_frame, text="View Inventory", command=submit_view_inventory)
    view_inventory_button.pack(pady=10)

    # add bike button
    add_bike_button = ttk.Button(inventory_frame, text="Add Bike", command=submit_add_bike)
    add_bike_button.pack(pady=10)

    # edit bike button
    edit_bike_button = ttk.Button(inventory_frame, text="Edit Bike", command=submit_edit_bike)
    edit_bike_button.pack(pady=10)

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

    # click to get reports
    submit_button = ttk.Button(reports_frame, text="Get Reports", command=submit_reports)
    submit_button.pack(pady=10)

    submit_full_reports = ttk.Button(reports_frame, text="Full Reports", command=lambda: submit_reports(all_reports=True))
    submit_full_reports.pack(pady=10)

# submit functions
def submit_new_ticket(customer_name_entry, customer_phone_entry, bike_selection_var, rental_hours_entry):
    """
    Submit the new ticket form.
    """
    # validate inputs
    if not customer_name_entry.get() or not customer_phone_entry.get() or not bike_selection_var.get() or not rental_hours_entry.get():
        raise_error("All fields are required.")
        return
    
    # validate types
    try:
        int(rental_hours_entry.get())
    except ValueError:
        raise_error("Planned rental hours must be an integer.")
        return
    
    # make customer object
    customer_name = customer_name_entry.get()
    customer_phone = customer_phone_entry.get()

    customer_obj = customer.Customer(id=0, name=customer_name, phone=customer_phone)

    # repack values
    customer_name = customer_name_entry.get() 
    bike_id = int(bike_selection_var.get().split(",")[0].split(":")[1].strip())
    rental_hours = int(rental_hours_entry.get())

    try:
        ticket = rental_backend.create_ticket(customer_obj, bike_id, rental_hours)
        print("New ticket created:", ticket)
        raise_response(f"Ticket ID {ticket.id} created successfully for {customer_name}.")
    except ValueError as e:
        print("Error creating ticket:", e)
        raise_error(str(e))

def submit_return_bike(ticket_id_entry, customer_name_entry, customer_phone_entry):
    """
    Submit the return bike form.
    """
    clear_response()

    # check if ticket is blank
    if not ticket_id_entry.get() == "":
        print("ticket id provided")
        # ticket is provided
        try:
            ticket_id = int(ticket_id_entry.get())

            # check if ticket exists
            ticket = rental_backend.get_ticket(ticket_id)
            if not ticket:
                raise_error("Ticket ID not found.")
                return
            
            if ticket.end_time is not None:
                raise_response(f"Bike ID {ticket.bike['id']} has already been returned on {iso_to_datetime(ticket.end_time)}.")
                return
            
            returned_ticket = rental_backend.return_bike(ticket_id)

            response_txt_label = f"Bike ID {returned_ticket.bike['id']} returned successfully.\n"\
                                 f"Total Fee: ${returned_ticket.total_fee} for {math.ceil((datetime.fromisoformat(returned_ticket.end_time) - datetime.fromisoformat(returned_ticket.start_time)).total_seconds() / 3600)} hours rented."
            print("Bike returned:", returned_ticket)
            raise_response(response_txt_label)

        except ValueError as e:
            print("Error returning bike:", e)
            raise_error(str(e))
    
    else:
        if not customer_name_entry.get() or not customer_phone_entry.get():
            raise_error("Either Ticket ID or Customer Information is required.")
            return
        
        print("customer info provided")
        
        # find ticket by customer info
        customer_name = str(customer_name_entry.get())
        customer_phone = str(customer_phone_entry.get())

        tickets = rental_backend.get_all_tickets()
        matched_ticket = []

        # add tickets that match customer info and are not yet returned
        for ticket in tickets:
            if ticket.customer['name'] == customer_name and str(ticket.customer['phone']) == customer_phone and ticket.end_time is None:
                matched_ticket.append(ticket)

        # output to user in case of multiple matches or no matches
        if len(matched_ticket) == 0:
            raise_error("No active tickets found for the provided customer information. Please return with a Ticket ID.")
            return
        elif len(matched_ticket) > 1:
            ticket_ids = [str(ticket.id) for ticket in matched_ticket]
            raise_response(f"Multiple active tickets found for the provided customer information. Please return with a Ticket ID. Matching Ticket IDs: {', '.join(ticket_ids)}")

            # display matched tickets
            scrollable_content = create_scrollable_frame(right_frame)

            txt = ""

            for ticket in matched_ticket:
                txt += f"Ticket ID: {ticket.id}, Bike ID: {ticket.bike['id']}, \nRented by {ticket.customer['name']} with phone {ticket.customer['phone']}, \nStart Time: {iso_to_datetime(ticket.start_time)}, Planned Hours: {ticket.planned_hours}\n\n"

            tickets_label = ttk.Label(scrollable_content, text=txt, justify="left")
            tickets_label.pack(pady=10)
        else:
            # proceed to return the matched ticket
            try:
                ticket_to_return = matched_ticket[0]
                returned_ticket = rental_backend.return_bike(ticket_to_return.id)
                response_txt_label = f"Bike ID {returned_ticket.bike['id']} returned successfully.\n"\
                                    f"Total Fee: ${returned_ticket.total_fee} for {math.ceil((datetime.fromisoformat(returned_ticket.end_time) - datetime.fromisoformat(returned_ticket.start_time)).total_seconds() / 3600)} hours rented."
                print("Bike returned:", returned_ticket)    

                raise_response(response_txt_label)
            except ValueError as e:
                print("Error returning bike:", e)
                raise_error(str(e))

def submit_reports(all_reports=False):
    """
    Submit the reports form.
    """
    # clear frame
    clear_right_frame()

    txt_label = ttk.Label(right_frame, text="Reports", width=64, anchor="center")
    txt_label.pack(pady=10)

    # get totals
    total_rentals = rental_backend.total_active_rentals()
    total_rentals_revenue = rental_backend.total_revenue()
    
    # get bikes out for rental
    active_tickets = rental_backend.get_all_tickets()
    reports_str = ""

    # combine bike and customer info for active rentals, omitting returned bikes
    for ticket in active_tickets:
        if ticket.end_time is None or all_reports:
            # calculate time from now
            hours_passed = 0

            if ticket.end_time is None:
                passed_time = datetime.now() - datetime.fromisoformat(ticket.start_time)
                hours_passed = passed_time.total_seconds() / 3600
            else:
                passed_time = datetime.fromisoformat(ticket.end_time) - datetime.fromisoformat(ticket.start_time)
                hours_passed = passed_time.total_seconds() / 3600

            # build report string
            reports_str += f"\nBike ID: {ticket.bike['id']}, {ticket.bike['make']} {ticket.bike['model']}, Rate: ${ticket.bike['hourly_rate']}/hr\n"\
                        f"Rented by {ticket.customer['name']} (Phone: {ticket.customer['phone']})\n"\
                        f"Ticket ID: {ticket.id}, Start Time: {iso_to_datetime(ticket.start_time)}\n"\
                        f"Planned Hours: {ticket.planned_hours}, Actual Hours: {math.ceil(hours_passed)}\n"
            if ticket.end_time is not None:
                reports_str += f"Returned at: {iso_to_datetime(ticket.end_time)}, Total Fee: ${ticket.total_fee}\n\n"
            else:
                reports_str += "Currently Rented Out\n\n"

    txt_label1 = ttk.Label(right_frame, text=f"Total Active Rentals: {total_rentals}", width=64, anchor="center")
    txt_label1.pack(pady=10)

    txt_label2 = ttk.Label(right_frame, text=f"Total Revenue from Active Rentals: ${total_rentals_revenue}", width=64, anchor="center")
    txt_label2.pack(pady=10)

    txt_label3 = ttk.Label(right_frame, text="Bikes Currently Rented Out:", width=64, anchor="center")
    txt_label3.pack(pady=10)

    # display bikes out
    scrollable_content = create_scrollable_frame(right_frame)

    bikes_out_label = ttk.Label(scrollable_content, text=reports_str, justify="left")
    bikes_out_label.pack(pady=10)

def submit_view_inventory():
    """
    Submit the view inventory form.
    """
    clear_response()
    clear_right_frame()

    title_label = ttk.Label(right_frame, text="Bike Inventory", width=64, anchor="center")
    title_label.pack(pady=10)

    subtitle_label = ttk.Label(right_frame, text="Viewing All Bikes", width=64, anchor="center")
    subtitle_label.pack(pady=10)

    # create a scrollable frame for the inventory list
    scrollable_content = create_scrollable_frame(right_frame)

    bike_list = rental_backend.list_inventory()
    inventory_str = ""

    for bike in bike_list:
        inventory_str += f"Bike ID: {bike.id}, {bike.make} {bike.model}, Rate: ${bike.hourly_rate}/hr, Status: {bike.status}\n"

    inventory_label = ttk.Label(scrollable_content, text=inventory_str, justify="left")
    inventory_label.pack(pady=10)

    # return to inventory form button
    back_button = ttk.Button(right_frame, text="Back to Inventory", command=lambda: clear_right_frame() or inventory_form())
    back_button.pack(pady=10)

def submit_add_bike():
    """
    Submit the add bike form.
    """
    clear_response()
    clear_right_frame()

    title_label = ttk.Label(right_frame, text="Add New Bike", width=64, anchor="center")
    title_label.pack(pady=10)

    # create labels and entry fields for adding a new bike
    make_label = ttk.Label(right_frame, text="Bike Make")
    make_label.pack(pady=5)

    make_entry = ttk.Entry(right_frame, width=64)
    make_entry.pack(pady=5)

    model_label = ttk.Label(right_frame, text="Bike Model")
    model_label.pack(pady=5)

    model_entry = ttk.Entry(right_frame, width=64)
    model_entry.pack(pady=5)

    # hourly rate
    hourly_rate_label = ttk.Label(right_frame, text="Hourly Rate ($)")
    hourly_rate_label.pack(pady=5)

    hourly_rate_entry = ttk.Entry(right_frame, width=64)
    hourly_rate_entry.pack(pady=5)

    # create a button to submit the new bike form
    submit_button = ttk.Button(right_frame, text="Submit", command=lambda: add_bike(make_entry, model_entry, hourly_rate_entry))
    submit_button.pack(pady=10)

    # return to inventory form button
    back_button = ttk.Button(right_frame, text="Back to Inventory", command=lambda: clear_right_frame() or inventory_form())
    back_button.pack(pady=10)

def add_bike(make_entry, model_entry, hourly_rate_entry):
    """
    Add a new bike to the inventory.
    """
    clear_response()

    # validate inputs
    if not make_entry.get() or not model_entry.get() or not hourly_rate_entry.get():
        raise_error("All fields are required.")
        return
    
    # validate types
    try:
        float(hourly_rate_entry.get())
    except ValueError:
        raise_error("Hourly rate must be a number.")
        return

    # create bike object
    bike_make = make_entry.get()
    bike_model = model_entry.get()
    bike_hourly_rate = float(hourly_rate_entry.get())

    bike_id = len(rental_backend.inventory) + 1
    new_bike = bike.Bike(id=bike_id, make=bike_make, model=bike_model, rented_by=None, hourly_rate=bike_hourly_rate)

    # add bike to backend
    try:
        rental_backend.add_bike(new_bike)
        print("New bike added:", new_bike)
        raise_response(f"Bike ID {new_bike.id} - {new_bike.make} {new_bike.model} added successfully to inventory.")
    except ValueError as e:
        print("Error adding bike:", e)
        raise_error(str(e))

def submit_edit_bike():
    """
    Submit the edit bike form.
    """
    clear_response()
    clear_right_frame()

    title_label = ttk.Label(right_frame, text="Edit Bikes", width=64, anchor="center")
    title_label.pack(pady=10)

    scrollable_content = create_scrollable_frame(right_frame)

    for bike in rental_backend.inventory:
        bike_frame = ttk.Frame(scrollable_content)
        bike_frame.pack(pady=10, fill="x", expand=True)

        edit_button = ttk.Button(bike_frame, text="Edit", command=lambda b=bike: edit_bike_form(b))
        edit_button.pack(side="left", padx=5)

        bike_info_label = ttk.Label(bike_frame, text=f"Bike ID: {bike.id}, {bike.make} {bike.model}\n Rate: ${bike.hourly_rate}/hr, Status: {bike.status}", width=64, anchor="w")
        bike_info_label.pack(side="left", padx=5)

    # return to inventory form button
    back_button = ttk.Button(right_frame, text="Back to Inventory", command=lambda: clear_right_frame() or inventory_form())
    back_button.pack(pady=10)
       
def edit_bike_form(bike):
    """
    Menu to edit a bike's information.
    """
    clear_response()
    clear_right_frame()

    title_label = ttk.Label(right_frame, text=f"Editing", width=64, anchor="center")
    title_label.pack(pady=10)

    bike_label = ttk.Label(right_frame, text=f"{bike.make} {bike.model}", font=("Helvetica", 14))
    bike_label.pack(pady=10)

    id_label = ttk.Label(right_frame, text=f"Bike ID: {bike.id}")
    id_label.pack(pady=5)

    make_label = ttk.Label(right_frame, text="Bike Make")
    make_label.pack(pady=5)

    make_entry = ttk.Entry(right_frame, width=64)
    make_entry.insert(0, bike.make)
    make_entry.pack(pady=5)

    model_label = ttk.Label(right_frame, text="Bike Model")
    model_label.pack(pady=5)

    model_entry = ttk.Entry(right_frame, width=64)
    model_entry.insert(0, bike.model)
    model_entry.pack(pady=5)
    
    # hourly rate
    hourly_rate_label = ttk.Label(right_frame, text="Hourly Rate ($)")
    hourly_rate_label.pack(pady=5)

    hourly_rate_entry = ttk.Entry(right_frame, width=64)
    hourly_rate_entry.insert(0, str(bike.hourly_rate))
    hourly_rate_entry.pack(pady=5)

    # status
    status_label = ttk.Label(right_frame, text=f"Status")
    status_label.pack(pady=5)

    status_options = ['available', 'rented', 'maintenance', 'unavailable', 'missing']

    status_dropdown = ttk.Combobox(right_frame, values=status_options, width=64, state="readonly")
    status_dropdown.set(bike.status)
    status_dropdown.pack(pady=5)

    # create a button to submit the edit bike form
    submit_button = ttk.Button(right_frame, text="Submit", command=lambda: save_edited_bike(bike, bike.id, make_entry, model_entry, hourly_rate_entry, status_dropdown))
    submit_button.pack(pady=10)

    # delete bike button
    delete_button = ttk.Button(right_frame, text="Delete Bike", command=lambda: delete_bike(bike.id))
    delete_button.pack(pady=10)

    # return to inventory form button
    back_button = ttk.Button(right_frame, text="Back to Inventory", command=lambda: clear_right_frame() or inventory_form())
    back_button.pack(pady=10)

    back_to_list_button = ttk.Button(right_frame, text="Back to Bike List", command=lambda: clear_right_frame() or submit_edit_bike())
    back_to_list_button.pack(pady=10)

def save_edited_bike(bike, bike_id, make_entry, model_entry, hourly_rate_entry, status_dropdown):
    """
    Save the edited bike information.
    """

    clear_response()

    # validate inputs
    if not make_entry.get() or not model_entry.get() or not status_dropdown.get() or not hourly_rate_entry.get():
        raise_error("All fields are required.")
        return
    
    # validate types
    try:
        float(hourly_rate_entry.get())
    except ValueError:
        raise_error("Hourly rate must be a number.")
        return

    # update bike in backend
    try:
        old_val = f"Bike ID {bike.id} - {bike.make} {bike.model}"
        bike = rental_backend.set_bike_status(bike_id, 'make', make_entry.get())
        bike = rental_backend.set_bike_status(bike_id, 'model', model_entry.get())
        bike = rental_backend.set_bike_status(bike_id, 'status', status_dropdown.get())
        bike = rental_backend.set_bike_status(bike_id, 'hourly_rate', float(hourly_rate_entry.get()))
        
        print("Bike updated:", bike)
        
        # refresh the inventory form
        clear_right_frame()
        inventory_form()
        new_str = f"Changed\n{old_val} to\nBike ID {bike.id} - {bike.make} {bike.model} successfully."
        raise_response(new_str)
    except ValueError as e:
        print("Error updating bike:", e)
        raise_error(str(e))


def delete_bike(bike_id):
    """
    Delete a bike from the inventory.
    """
    global delete_clicks
    delete_clicks += 1

    if delete_clicks >= 2:
        clear_response()
        try:
            rental_backend.remove_bike(bike_id)
            print("Bike deleted:", bike_id)
            clear_right_frame()
            inventory_form()
            raise_response(f"Bike ID {bike_id} deleted successfully from inventory.")
        except ValueError as e:
            print("Error deleting bike:", e)
            raise_error(str(e))
        delete_clicks = 0
    else:
        raise_response("WARNING: Are you sure you want to delete this bike? This action cannot be undone.\nClick 'Delete Bike' again to confirm.")

def clear_right_frame():
    """
    Clear the right frame to navigate to a new page.
    """
    for widget in right_frame.winfo_children():
        widget.destroy()

def raise_response(message):
    """
    Raise a response message in the response frame.
    """
    for widget in response_frame.winfo_children():
        widget.destroy()
    txt_label = ttk.Label(response_frame, text=message, foreground="white")
    txt_label.pack(pady=10)

def raise_error(message):
    """
    Raise an error message in the response frame.
    """
    for widget in response_frame.winfo_children():
        widget.destroy()
    txt_label = ttk.Label(response_frame, text=f"Error: {message}", foreground="red")
    txt_label.pack(pady=10)
    
def clear_response():
    """
    Clear the response frame.
    """
    for widget in response_frame.winfo_children():
        widget.destroy()

def iso_to_datetime(iso_str):
    """
    Convert ISO string to readable datetime.
    """
    return datetime.fromisoformat(iso_str).strftime("%Y-%m-%d %H:%M:%S")

def create_scrollable_frame(parent):
    """
    Create a scrollable frame and return the container and content frame.
    """
    scrollable_frame = ttk.Frame(parent)
    scrollable_frame.pack(fill="both", expand=True)

    canvas = tkinter.Canvas(scrollable_frame, height=500)
    scrollbar = ttk.Scrollbar(scrollable_frame, orient="vertical", command=canvas.yview)

    scrollable_content = ttk.Frame(canvas)
    scrollable_content.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_content, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    return scrollable_content

# launch the app
sv_ttk.use_dark_theme(root)

if __name__ == "__main__":
    main_page()
    root.mainloop()