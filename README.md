# Car Rental System

A comprehensive command-line car rental management application built with Python, designed to streamline car rental operations for both customers and administrators.

## 🚗 Overview

The Car Rental System is a console-based application that facilitates car rentals while providing robust administrative functionalities. The system features role-based access control, rental management, and an innovative branch activity system to enhance customer experience.

## ✨ Key Features

### 👥 User Management
- **Secure Authentication**: User registration and login system
- **Role-Based Access**: Separate interfaces for customers and administrators
- **Profile Management**: Users can view and update their profiles

### 🚙 Car Management
- **Inventory Control**: Admins can add, edit, and delete vehicles
- **Branch Assignment**: Cars are assigned to specific branches
- **Availability Tracking**: Real-time car availability status

### 📅 Rental Booking
- **Car Browse & Select**: Customers can view available cars with specifications
- **Flexible Duration**: Select custom rental periods within car limits
- **Automatic Pricing**: System calculates total rental charges
- **Branch Activities**: Optional add-on activities near rental locations

### 🔧 Rental Management  
- **Approval Workflow**: Admins can approve or decline rental requests
- **Status Tracking**: Real-time booking status for customers
- **Branch Operations**: Multi-location support with branch-specific management

### 🎯 Branch Activity System *(Innovative Feature)*
- **Local Attractions**: Add activities near each branch (museums, zoos, etc.)
- **Trip Planning**: Help customers plan their journeys
- **Revenue Enhancement**: Generate additional income through activity bookings

## 🛠 Installation & Setup

### Prerequisites
- Python 3.7 or higher
- Anaconda (recommended for dependency management)

### Step 1: Install Anaconda

**macOS/Linux:**
```bash
bash ~/Downloads/Anaconda3-*.sh
```

**Windows:**
1. Double-click the downloaded `.exe` installer
2. Choose "Just Me" or "All Users" (if admin rights available)
3. Install to default location: `C:\Users\<User>\Anaconda3`
4. Optionally add Anaconda to your PATH
5. Click Finish

### Step 2: Clone Repository
```bash
# Extract the downloaded file and navigate to project directory
cd car-rental-system
```

### Step 3: Run Application
```bash
python main.py
```

> **Note**: The database (`db/car_rental.db`) will be created automatically on first run, along with default admin user and branches.

## 🚀 Getting Started

### Default Admin Access
- **Email**: `admin@test.com`
- **Password**: `asdasd123`

> ⚠️ **Important**: Change the default password immediately after first login for security.

### First-Time Setup Workflow
1. Login as admin using default credentials
2. Update admin password (Menu Option 2)
3. Add branches (Menu Option 9)
4. Add branch activities (Menu Option 10)
5. Add cars to branches (Menu Option 11)
6. Create customer accounts or let customers self-register

## 📖 User Guide

### Admin Features

#### Main Admin Menu
| Option | Feature | Description |
|--------|---------|-------------|
| 1 | View Profile | Display admin profile information |
| 2 | Update Profile | Modify admin profile details |
| 3 | View All Users | List all system users |
| 4-5 | Search Users | Find users by name or email |
| 6 | Create User | Add new customers or admins |
| 7 | Update User | Modify user information |
| 8 | Delete User | Remove users from system |
| 9 | Branch Menu | Manage rental branches |
| 10 | Branch Activity Menu | Manage location-based activities |
| 11 | Car Menu | Manage vehicle inventory |
| 12 | Logout | Exit admin session |

#### Branch Management
- **View Branches**: Display all rental locations
- **Create Branch**: Add new rental locations
- **Update Branch**: Modify branch details
- **Delete Branch**: Remove branches (protected if in use)

#### Branch Activity Management
- **View Activities**: List all available activities
- **Create Activity**: Add attractions near branches
- **Update Activity**: Modify activity details
- **Delete Activity**: Remove activities (protected if booked)

#### Car Management
- **View Cars**: Display vehicle inventory
- **Create Car**: Add vehicles to specific branches
- **Update Car**: Modify vehicle details
- **Delete Car**: Remove vehicles (protected if booked)
- **View Bookings**: Review and approve/reject rental requests

### Customer Features

#### Customer Menu
| Option | Feature | Description |
|--------|---------|-------------|
| 1 | View Profile | Display personal information |
| 2 | Update Profile | Modify account details |
| 3 | View Available Cars | Browse rental inventory |
| 4 | Rent A Car | Start rental booking process |
| 5 | View Bookings | Check rental request status |
| 0 | Logout | Exit customer session |

#### Rental Process
1. **Select Branches**: Choose pickup and return locations
2. **Browse Cars**: View available vehicles at pickup branch
3. **Choose Dates**: Select rental period within car limits
4. **Add Activities**: Optional local attractions (additional cost)
5. **Confirm Booking**: Submit for admin approval
6. **Await Approval**: Monitor booking status
7. **Complete Rental**: Visit branch for payment and pickup

## 📁 Project Structure

```
car-rental-system/
├── db/                          # Database layer
│   ├── database.py             # Database initialization
│   ├── migration.py            # Table creation queries
│   └── seed.py                 # Default data setup
├── factories/                   # Default record creators
│   ├── branch.py               # Default branches
│   └── user.py                 # Default admin user
├── forms/                       # CLI input validation
│   ├── base_form.py            # Base form class
│   ├── branch_activity_form.py # Branch activity inputs
│   ├── branch_form.py          # Branch inputs
│   ├── car_form.py             # Car inputs
│   ├── car_rent_booking_*.py   # Booking-related forms
│   └── user_form.py            # User inputs
├── menus/                       # CLI interface
│   ├── admin_*.py              # Admin menu interfaces
│   ├── customer_menu.py        # Customer interface
│   └── login_menu.py           # Authentication interface
├── models/                      # Data access layer
│   ├── base_model.py           # Generic CRUD operations
│   ├── branch_*.py             # Branch-related models
│   ├── car_*.py                # Car-related models
│   └── user_model.py           # User model
├── services/                    # Business logic
│   ├── authentication.py       # User authentication
│   └── calculate_total_cost.py # Pricing calculations
└── main.py                     # Application entry point
```

## 🔧 Technical Details

### Database
- **Type**: SQLite
- **File**: `db/car_rental.db` (auto-created)
- **Architecture**: Model-based with generic CRUD operations

### Security Features
- Role-based access control
- Input validation on all forms
- Protected deletion of referenced records
- Secure user authentication

### Data Validation
- Form validation prevents invalid data entry
- Date validation ensures logical rental periods
- Business rule enforcement (min/max rental periods)

## 🚨 Known Issues & Limitations

- **Security**: Authentication system needs enhancement for production use
- **Interface**: Console-based interface only (no GUI)
- **Scalability**: Designed for small to medium-scale operations
- **Payment**: No integrated payment processing (manual payment at branch)

## 🗺 Future Enhancements

- Web-based user interface
- Integrated payment gateway
- Email notifications
- Reporting and analytics dashboard
- Mobile application
- Advanced search and filtering
- Customer loyalty program
- Add Google Maps integration for branch activities and branch locations

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 👨‍💻 Credits

**Developer:** Alex Rupom Hasdak  
**Email:** alexrupom@hotmail.com  
**Institution:** Yoobee Colleges, New Zealand  
**Bitbucket:** @alexrupomh

## 📞 Support

For support and questions, please open an issue in the project repository.

---

**Built with ❤️ for efficient car rental management**