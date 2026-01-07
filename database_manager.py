import sqlite3
from datetime import datetime
from typing import Optional


class DatabaseManager:
    """Manages SQLite database for Personal CRM"""
    
    def __init__(self, db_name: str = "personal_crm.db"):
        """Initialize database connection"""
        self.db_name = db_name
        self.conn = None
        
    def connect(self):
        """Connect to the database"""
        self.conn = sqlite3.connect(self.db_name)
        self.conn.row_factory = sqlite3.Row  # Enable column access by name
        # Enable foreign key constraints
        self.conn.execute("PRAGMA foreign_keys = ON")
        return self.conn
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
            
    def initialize_database(self):
        """Create all tables if they don't exist"""
        self.connect()
        cursor = self.conn.cursor()
        
        # Create contacts table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS contacts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                linkedin_url TEXT,
                role TEXT,
                company TEXT,
                last_contact_date DATE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Create interactions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS interactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                contact_id INTEGER NOT NULL,
                date DATE NOT NULL,
                summary TEXT NOT NULL,
                action_items TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (contact_id) REFERENCES contacts(id) ON DELETE CASCADE
            )
        """)
        
        # Create interests table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS interests (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                contact_id INTEGER NOT NULL,
                topic TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (contact_id) REFERENCES contacts(id) ON DELETE CASCADE
            )
        """)
        
        # Create indexes for better query performance
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_interactions_contact_id 
            ON interactions(contact_id)
        """)
        
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_interests_contact_id 
            ON interests(contact_id)
        """)
        
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_contacts_last_contact_date 
            ON contacts(last_contact_date)
        """)
        
        self.conn.commit()
        print(f"Database '{self.db_name}' initialized successfully!")
        print("Created tables: contacts, interactions, interests")
        
    def get_connection(self):
        """Get the current database connection"""
        if not self.conn:
            self.connect()
        return self.conn


def main():
    """Main function to initialize the database"""
    db_manager = DatabaseManager()
    db_manager.initialize_database()
    db_manager.close()
    print("\nDatabase setup complete!")


if __name__ == "__main__":
    main()


