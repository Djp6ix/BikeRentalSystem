from bike import Bike
from customer import Customer
from ticket import Ticket
from datetime import datetime
import json

class RentalManager:
    def __init__(self):
        self.inventory = []  # list of Bike objects
        self.active_tickets = {}  # dict: ticket_id -> Ticket
        self.load_data()

    # --------------------
    # JSON Persistence
    # --------------------
    def load_data(self, inventory_file='inventory.json', tickets_file='tickets.json'):
        """Load bikes and tickets from JSON files."""
        # Load bikes
        try:
            with open(inventory_file, 'r') as file:
                bikes_data = json.loads(file.read())
                self.inventory = [Bike(**b) for b in bikes_data]
        except FileNotFoundError:
            self.inventory = []

        # Load tickets
        try:
            with open(tickets_file, 'r') as file:
                tickets_data = json.loads(file.read())
                self.active_tickets = {t['id']: Ticket(**t) for t in tickets_data}
        except FileNotFoundError:
            self.active_tickets = {}

    def save_data(self, inventory_file='inventory.json', tickets_file='tickets.json'):
        """Save bikes and tickets to JSON files."""
        with open(inventory_file, 'w') as file:
            json.dump([b.__dict__ for b in self.inventory], file, indent=4)
        with open(tickets_file, 'w') as file:
            json.dump([t.__dict__ for t in self.active_tickets.values()], file, indent=4)

    # --------------------
    # Bike Inventory
    # --------------------
    def add_bike(self, bike: Bike):
        """Add a new bike to the inventory."""
        self.inventory.append(bike)
        self.save_data()

    def list_available_bikes(self):
        """Return a list of bikes that are available for rental."""
        return [b for b in self.inventory if b.status == 'available']
    
    def list_rented_bikes(self):
        """Return a list of bikes that are currently rented out."""
        return [b for b in self.inventory if b.status == 'rented']
    
    def list_any_bikes(self, status: str):
        """Return a list of bikes filtered by status."""
        return [b for b in self.inventory if b.status == status]
    
    def list_inventory(self):
        """Return the full bike inventory."""
        return self.inventory
    
    def set_bike_status(self, bike_id: int, status: str, new_value = None):
        """Set the status of a bike."""
        for bike in self.inventory:
            if bike.id == bike_id:
                bike.__setattr__(status, new_value)
                self.save_data()
                return bike
        raise ValueError("Bike not found")
    
    def remove_bike(self, bike_id: int):
        """Remove a bike from the inventory."""
        # DONT SHIFT THE IDS OF OTHER BIKES
        
        for i, bike in enumerate(self.inventory):
            if bike.id == bike_id:
                del self.inventory[i]
                self.save_data()
                return
            
        raise ValueError("Bike not found")

    # --------------------
    # Ticket Management
    # --------------------
    def create_ticket(self, customer: Customer, bike_id: int, hours: int):
        """Create a new rental ticket."""
        bike = next((b for b in self.inventory if b.id == bike_id and b.status == 'available'), None)
        if not bike:
            raise ValueError("Bike not available")
        
        # repack customer object into a dict
        cust_id = len(self.active_tickets) + 1
        customer.id = cust_id
        customer_str = {"id": customer.id, "name": customer.name, "phone": customer.phone}

        # repack bike
        bike_str = {"id": bike.id, "make": bike.make, "model": bike.model, "hourly_rate": bike.hourly_rate, "status": "rented"}

        ticket_id = len(self.active_tickets) + 1
        start_time = datetime.now().isoformat() # store as ISO string
        ticket = Ticket(
            id=ticket_id,
            bike=bike_str,
            customer=customer_str,
            start_time=start_time,
            planned_hours=hours,
            end_time=None,
            total_fee=0
        )

        # Mark bike as rented in inventory
        self.set_bike_status(bike.id, 'status', 'rented')
        self.set_bike_status(bike.id, 'rented_by', customer.id)

        self.active_tickets[ticket_id] = ticket
        
        self.save_data()
        return ticket

    def return_bike(self, ticket_id: int):
        """Return a bike and calculate total fee."""
        ticket = self.active_tickets.get(ticket_id)
        if not ticket:
            raise ValueError("Ticket not found")
        
        end_time = datetime.now().isoformat()

        # Calculate total fee
        hours_rented = (datetime.fromisoformat(end_time) - datetime.fromisoformat(ticket.start_time)).total_seconds() / 3600

        ticket.end_time = end_time
        ticket.bike['status'] = 'available'

        # Hourly rate is rounded up.
        total_fee = int(-(-hours_rented // 1)) * ticket.bike['hourly_rate']  # Ceiling division
        ticket.total_fee = total_fee
        

        # Mark bike as available in inventory
        self.set_bike_status(ticket.bike['id'], 'status', 'available')
        self.set_bike_status(ticket.bike['id'], 'rented_by', None)

        # Remove ticket from active tickets
        # del self.active_tickets[ticket_id]
        # self.save_data()

        # From hong, we want to keep the ticket for records, so we won't delete it.
        # just mark the end_time and total_fee and leave the ticket alone.

        self.save_data()
        return ticket
    
    def get_ticket(self, ticket_id: int):
        """Return the ticket object for a given ticket ID."""
        return self.active_tickets.get(ticket_id)
    
    def active_tickets_list(self):
        """Return a list of all active tickets."""
        return list(self.active_tickets.values())
    
    def get_all_tickets(self):
        """Return all tickets."""
        return self.active_tickets.values()

    # --------------------
    # Simple Reports
    # --------------------
    def total_active_rentals(self):
        """Return the number of active rentals."""
        return len(self.active_tickets)

    def total_revenue(self):
        """Return total revenue from completed tickets."""
        # For simplicity, calculate from tickets that have end_time
        completed_tickets = [t for t in self.active_tickets.values() if t.end_time is not None]
        return sum(t.total_fee for t in completed_tickets)