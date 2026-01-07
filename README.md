# Personal CRM - Professional Network Manager

A comprehensive Personal CRM system built with Python, SQLite, and Streamlit for managing professional relationships with a focus on context and interests.

## 📋 Features

### Database Schema
- **Contacts**: Store name, role, company, LinkedIn URL, and last contact date
- **Interactions**: Track conversations, meetings, and action items
- **Interests**: Categorize contacts by topics and interests

### Streamlit UI
- **📊 Dashboard**: View statistics, recent interactions, and follow-up reminders
- **➕ Add Contact**: Easy-to-use form with support for multiple interests
- **👥 My Network**: Browse, search, and manage contacts with detailed profiles
- **🔍 Search**: Filter by name, role, company, or interest topics
- **📅 Interaction Tracking**: Add and view interaction history for each contact

## 🚀 Installation

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install streamlit pandas
```

### 2. Initialize Database (Optional - Auto-initializes on first run)

```bash
python database_manager.py
```

### 3. Run Test Script (Optional - Populate with dummy data)

```bash
python main.py
```

## 💻 Usage

### Start the Streamlit Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

### Using the Application

1. **Dashboard**: 
   - View network statistics
   - See contacts needing follow-up (30+ days)
   - Browse recent interactions
   - View popular interests

2. **Add Contact**:
   - Fill in contact details (Name is required)
   - Add comma-separated interests
   - Optionally set last contact date
   - Click "Save Contact"

3. **My Network**:
   - Search for contacts by any field
   - Switch between Table and Detailed views
   - Expand contacts to see full profiles
   - Add interactions directly from contact cards
   - Delete contacts if needed

## 📁 Project Structure

```
Linkdin Project/
├── app.py                  # Streamlit UI application
├── database_manager.py     # Database initialization and connection
├── crud_operations.py      # CRUD operations for all tables
├── main.py                 # Test script with dummy data
├── requirements.txt        # Python dependencies
├── personal_crm.db        # SQLite database (created on first run)
└── README.md              # This file
```

## 🛠️ Technology Stack

- **Python 3.x**
- **SQLite3**: Lightweight database
- **Streamlit**: Modern web UI framework
- **Pandas**: Data manipulation and display

## 📊 Database Schema

### Contacts Table
- id (PRIMARY KEY)
- name (TEXT, NOT NULL)
- linkedin_url (TEXT)
- role (TEXT)
- company (TEXT)
- last_contact_date (DATE)
- created_at, updated_at (TIMESTAMP)

### Interactions Table
- id (PRIMARY KEY)
- contact_id (FOREIGN KEY → contacts.id)
- date (DATE, NOT NULL)
- summary (TEXT, NOT NULL)
- action_items (TEXT)
- created_at (TIMESTAMP)

### Interests Table
- id (PRIMARY KEY)
- contact_id (FOREIGN KEY → contacts.id)
- topic (TEXT, NOT NULL)
- created_at (TIMESTAMP)

## 🎯 Key Features

✅ **Foreign Key Constraints**: Automatic CASCADE delete  
✅ **Indexed Queries**: Fast lookups on foreign keys  
✅ **Auto-Update**: Last contact date updates with interactions  
✅ **Search Functionality**: Multi-field search across contacts  
✅ **Follow-up Reminders**: Identify contacts needing attention  
✅ **Interest Tracking**: Find contacts by shared interests  
✅ **Clean UI**: Professional Streamlit interface with custom styling  
✅ **Session Management**: Persistent state across page navigation  

## 📝 API Examples

### Using CRUD Operations Programmatically

```python
from database_manager import DatabaseManager
from crud_operations import CRMOperations

# Initialize
db_manager = DatabaseManager("personal_crm.db")
db_manager.initialize_database()
crm = CRMOperations(db_manager)

# Add a contact
contact_id = crm.add_contact(
    name="John Doe",
    role="Software Engineer",
    company="Tech Corp",
    linkedin_url="https://linkedin.com/in/johndoe"
)

# Add interests
crm.add_interest(contact_id, "Python")
crm.add_interest(contact_id, "Machine Learning")

# Add interaction
crm.add_interaction(
    contact_id=contact_id,
    date="2026-01-07",
    summary="Coffee meeting to discuss collaboration",
    action_items="Follow up next week"
)

# Search contacts
results = crm.search_contacts("Software")
ai_enthusiasts = crm.search_by_interest("AI")

# Get full profile
profile = crm.get_contact_full_profile(contact_id)

# Close connection
db_manager.close()
```

## 🔮 Future Enhancements

- Email integration
- LinkedIn API integration
- Automated follow-up reminders
- Export to CSV/Excel
- Calendar integration
- Contact notes and tags
- Relationship strength scoring
- Network visualization

## 📄 License

Free to use for personal and professional networking purposes.

## 🤝 Contributing

Feel free to fork, modify, and enhance this CRM system!

---

Built with ❤️ for better professional relationship management

