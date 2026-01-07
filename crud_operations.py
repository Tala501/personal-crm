import sqlite3
from datetime import datetime
from typing import List, Optional, Dict, Any
from database_manager import DatabaseManager


class CRMOperations:
    """CRUD operations for Personal CRM"""
    
    def __init__(self, db_manager: DatabaseManager):
        """Initialize with database manager"""
        self.db_manager = db_manager
        self.conn = db_manager.get_connection()
    
    # ==================== CONTACTS OPERATIONS ====================
    
    def add_contact(self, name: str, linkedin_url: Optional[str] = None,
                   role: Optional[str] = None, company: Optional[str] = None,
                   last_contact_date: Optional[str] = None) -> int:
        """
        Add a new contact to the database
        
        Args:
            name: Contact's full name
            linkedin_url: LinkedIn profile URL
            role: Job title/role
            company: Company name
            last_contact_date: Date of last contact (YYYY-MM-DD format)
            
        Returns:
            ID of the newly created contact
        """
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO contacts (name, linkedin_url, role, company, last_contact_date)
            VALUES (?, ?, ?, ?, ?)
        """, (name, linkedin_url, role, company, last_contact_date))
        self.conn.commit()
        return cursor.lastrowid
    
    def get_contact(self, contact_id: int) -> Optional[Dict[str, Any]]:
        """Get a contact by ID"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM contacts WHERE id = ?", (contact_id,))
        row = cursor.fetchone()
        return dict(row) if row else None
    
    def get_all_contacts(self) -> List[Dict[str, Any]]:
        """Get all contacts"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM contacts ORDER BY name")
        return [dict(row) for row in cursor.fetchall()]
    
    def update_contact(self, contact_id: int, **kwargs) -> bool:
        """
        Update contact fields
        
        Args:
            contact_id: ID of the contact to update
            **kwargs: Fields to update (name, linkedin_url, role, company, last_contact_date)
            
        Returns:
            True if contact was updated, False otherwise
        """
        valid_fields = ['name', 'linkedin_url', 'role', 'company', 'last_contact_date']
        updates = {k: v for k, v in kwargs.items() if k in valid_fields}
        
        if not updates:
            return False
        
        # Add updated_at timestamp
        updates['updated_at'] = datetime.now().isoformat()
        
        set_clause = ', '.join([f"{k} = ?" for k in updates.keys()])
        values = list(updates.values()) + [contact_id]
        
        cursor = self.conn.cursor()
        cursor.execute(f"UPDATE contacts SET {set_clause} WHERE id = ?", values)
        self.conn.commit()
        return cursor.rowcount > 0
    
    def delete_contact(self, contact_id: int) -> bool:
        """Delete a contact and all associated data"""
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM contacts WHERE id = ?", (contact_id,))
        self.conn.commit()
        return cursor.rowcount > 0
    
    def search_contacts(self, search_term: str) -> List[Dict[str, Any]]:
        """Search contacts by name, role, or company"""
        cursor = self.conn.cursor()
        search_pattern = f"%{search_term}%"
        cursor.execute("""
            SELECT * FROM contacts 
            WHERE name LIKE ? OR role LIKE ? OR company LIKE ?
            ORDER BY name
        """, (search_pattern, search_pattern, search_pattern))
        return [dict(row) for row in cursor.fetchall()]
    
    # ==================== INTERACTIONS OPERATIONS ====================
    
    def add_interaction(self, contact_id: int, date: str, summary: str,
                       action_items: Optional[str] = None) -> int:
        """
        Add a new interaction for a contact
        
        Args:
            contact_id: ID of the contact
            date: Date of interaction (YYYY-MM-DD format)
            summary: Description of the interaction
            action_items: Follow-up tasks/notes
            
        Returns:
            ID of the newly created interaction
        """
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO interactions (contact_id, date, summary, action_items)
            VALUES (?, ?, ?, ?)
        """, (contact_id, date, summary, action_items))
        
        # Update last_contact_date in contacts table
        cursor.execute("""
            UPDATE contacts SET last_contact_date = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        """, (date, contact_id))
        
        self.conn.commit()
        return cursor.lastrowid
    
    def get_interaction(self, interaction_id: int) -> Optional[Dict[str, Any]]:
        """Get an interaction by ID"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM interactions WHERE id = ?", (interaction_id,))
        row = cursor.fetchone()
        return dict(row) if row else None
    
    def get_contact_interactions(self, contact_id: int) -> List[Dict[str, Any]]:
        """Get all interactions for a specific contact"""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT * FROM interactions 
            WHERE contact_id = ? 
            ORDER BY date DESC
        """, (contact_id,))
        return [dict(row) for row in cursor.fetchall()]
    
    def update_interaction(self, interaction_id: int, **kwargs) -> bool:
        """Update interaction fields"""
        valid_fields = ['date', 'summary', 'action_items']
        updates = {k: v for k, v in kwargs.items() if k in valid_fields}
        
        if not updates:
            return False
        
        set_clause = ', '.join([f"{k} = ?" for k in updates.keys()])
        values = list(updates.values()) + [interaction_id]
        
        cursor = self.conn.cursor()
        cursor.execute(f"UPDATE interactions SET {set_clause} WHERE id = ?", values)
        self.conn.commit()
        return cursor.rowcount > 0
    
    def delete_interaction(self, interaction_id: int) -> bool:
        """Delete an interaction"""
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM interactions WHERE id = ?", (interaction_id,))
        self.conn.commit()
        return cursor.rowcount > 0
    
    # ==================== INTERESTS OPERATIONS ====================
    
    def add_interest(self, contact_id: int, topic: str) -> int:
        """
        Add an interest/topic for a contact
        
        Args:
            contact_id: ID of the contact
            topic: Interest or topic area
            
        Returns:
            ID of the newly created interest
        """
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO interests (contact_id, topic)
            VALUES (?, ?)
        """, (contact_id, topic))
        self.conn.commit()
        return cursor.lastrowid
    
    def get_contact_interests(self, contact_id: int) -> List[Dict[str, Any]]:
        """Get all interests for a specific contact"""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT * FROM interests 
            WHERE contact_id = ? 
            ORDER BY topic
        """, (contact_id,))
        return [dict(row) for row in cursor.fetchall()]
    
    def update_interest(self, interest_id: int, topic: str) -> bool:
        """Update an interest topic"""
        cursor = self.conn.cursor()
        cursor.execute("UPDATE interests SET topic = ? WHERE id = ?", (topic, interest_id))
        self.conn.commit()
        return cursor.rowcount > 0
    
    def delete_interest(self, interest_id: int) -> bool:
        """Delete an interest"""
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM interests WHERE id = ?", (interest_id,))
        self.conn.commit()
        return cursor.rowcount > 0
    
    def search_by_interest(self, topic: str) -> List[Dict[str, Any]]:
        """Find all contacts interested in a specific topic"""
        cursor = self.conn.cursor()
        search_pattern = f"%{topic}%"
        cursor.execute("""
            SELECT DISTINCT c.* FROM contacts c
            JOIN interests i ON c.id = i.contact_id
            WHERE i.topic LIKE ?
            ORDER BY c.name
        """, (search_pattern,))
        return [dict(row) for row in cursor.fetchall()]
    
    # ==================== ADVANCED QUERIES ====================
    
    def get_contact_full_profile(self, contact_id: int) -> Optional[Dict[str, Any]]:
        """
        Get complete profile for a contact including interactions and interests
        
        Returns:
            Dictionary with contact info, interactions list, and interests list
        """
        contact = self.get_contact(contact_id)
        if not contact:
            return None
        
        contact['interactions'] = self.get_contact_interactions(contact_id)
        contact['interests'] = self.get_contact_interests(contact_id)
        
        return contact
    
    def get_contacts_needing_followup(self, days: int = 30) -> List[Dict[str, Any]]:
        """Get contacts not contacted in the last N days"""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT * FROM contacts
            WHERE last_contact_date IS NULL 
               OR date(last_contact_date) < date('now', '-' || ? || ' days')
            ORDER BY last_contact_date ASC NULLS FIRST
        """, (days,))
        return [dict(row) for row in cursor.fetchall()]
    
    def get_recent_interactions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get most recent interactions across all contacts"""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT i.*, c.name as contact_name, c.company
            FROM interactions i
            JOIN contacts c ON i.contact_id = c.id
            ORDER BY i.date DESC
            LIMIT ?
        """, (limit,))
        return [dict(row) for row in cursor.fetchall()]
    
    def get_statistics(self) -> Dict[str, int]:
        """Get database statistics"""
        cursor = self.conn.cursor()
        
        cursor.execute("SELECT COUNT(*) as count FROM contacts")
        total_contacts = cursor.fetchone()['count']
        
        cursor.execute("SELECT COUNT(*) as count FROM interactions")
        total_interactions = cursor.fetchone()['count']
        
        cursor.execute("SELECT COUNT(DISTINCT topic) as count FROM interests")
        unique_interests = cursor.fetchone()['count']
        
        return {
            'total_contacts': total_contacts,
            'total_interactions': total_interactions,
            'unique_interests': unique_interests
        }
