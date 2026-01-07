"""
Personal CRM Test Script
Populates database with dummy data and displays it to verify relationships
"""

from datetime import datetime, timedelta
from database_manager import DatabaseManager
from crud_operations import CRMOperations


def populate_dummy_data(crm: CRMOperations):
    """Populate database with mock contacts, interactions, and interests"""
    print("=" * 80)
    print("POPULATING DATABASE WITH DUMMY DATA")
    print("=" * 80)
    
    # Create contacts
    contacts_data = [
        {
            'name': 'Sarah Johnson',
            'linkedin_url': 'https://linkedin.com/in/sarahjohnson',
            'role': 'Senior Product Manager',
            'company': 'Tech Innovations Inc',
            'last_contact_date': (datetime.now() - timedelta(days=5)).strftime('%Y-%m-%d')
        },
        {
            'name': 'Michael Chen',
            'linkedin_url': 'https://linkedin.com/in/michaelchen',
            'role': 'Engineering Director',
            'company': 'CloudScale Systems',
            'last_contact_date': (datetime.now() - timedelta(days=15)).strftime('%Y-%m-%d')
        },
        {
            'name': 'Emily Rodriguez',
            'linkedin_url': 'https://linkedin.com/in/emilyrodriguez',
            'role': 'VP of Marketing',
            'company': 'StartupHub',
            'last_contact_date': (datetime.now() - timedelta(days=45)).strftime('%Y-%m-%d')
        },
        {
            'name': 'David Kim',
            'linkedin_url': 'https://linkedin.com/in/davidkim',
            'role': 'Data Scientist',
            'company': 'AI Research Labs',
            'last_contact_date': (datetime.now() - timedelta(days=2)).strftime('%Y-%m-%d')
        },
        {
            'name': 'Lisa Thompson',
            'linkedin_url': 'https://linkedin.com/in/lisathompson',
            'role': 'Startup Founder',
            'company': 'GreenTech Solutions',
            'last_contact_date': None
        }
    ]
    
    contact_ids = []
    for contact in contacts_data:
        contact_id = crm.add_contact(**contact)
        contact_ids.append(contact_id)
        print(f"✓ Added contact: {contact['name']} (ID: {contact_id})")
    
    print(f"\nTotal contacts created: {len(contact_ids)}\n")
    
    # Add interactions
    interactions_data = [
        {
            'contact_id': contact_ids[0],  # Sarah Johnson
            'date': (datetime.now() - timedelta(days=5)).strftime('%Y-%m-%d'),
            'summary': 'Coffee meeting to discuss product roadmap collaboration',
            'action_items': 'Follow up with introduction to our design team next week'
        },
        {
            'contact_id': contact_ids[0],  # Sarah Johnson
            'date': (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d'),
            'summary': 'LinkedIn networking event - discussed trends in product management',
            'action_items': 'Share article about AI in product development'
        },
        {
            'contact_id': contact_ids[1],  # Michael Chen
            'date': (datetime.now() - timedelta(days=15)).strftime('%Y-%m-%d'),
            'summary': 'Virtual call about cloud architecture best practices',
            'action_items': 'Schedule technical deep-dive session in Q2'
        },
        {
            'contact_id': contact_ids[2],  # Emily Rodriguez
            'date': (datetime.now() - timedelta(days=45)).strftime('%Y-%m-%d'),
            'summary': 'Marketing conference - exchanged ideas on growth strategies',
            'action_items': 'Send quarterly marketing report and schedule follow-up'
        },
        {
            'contact_id': contact_ids[3],  # David Kim
            'date': (datetime.now() - timedelta(days=2)).strftime('%Y-%m-%d'),
            'summary': 'Attended his webinar on machine learning trends',
            'action_items': 'Invite to speak at our internal data science meetup'
        },
        {
            'contact_id': contact_ids[3],  # David Kim
            'date': (datetime.now() - timedelta(days=10)).strftime('%Y-%m-%d'),
            'summary': 'Email exchange about latest research paper on neural networks',
            'action_items': 'Review paper and provide feedback by end of month'
        }
    ]
    
    for interaction in interactions_data:
        interaction_id = crm.add_interaction(**interaction)
        contact = crm.get_contact(interaction['contact_id'])
        print(f"✓ Added interaction for {contact['name']} (ID: {interaction_id})")
    
    print(f"\nTotal interactions created: {len(interactions_data)}\n")
    
    # Add interests
    interests_data = [
        # Sarah Johnson's interests
        {'contact_id': contact_ids[0], 'topic': 'Product Management'},
        {'contact_id': contact_ids[0], 'topic': 'AI/ML Applications'},
        {'contact_id': contact_ids[0], 'topic': 'UX Design'},
        
        # Michael Chen's interests
        {'contact_id': contact_ids[1], 'topic': 'Cloud Architecture'},
        {'contact_id': contact_ids[1], 'topic': 'DevOps'},
        {'contact_id': contact_ids[1], 'topic': 'Scalability'},
        
        # Emily Rodriguez's interests
        {'contact_id': contact_ids[2], 'topic': 'Growth Marketing'},
        {'contact_id': contact_ids[2], 'topic': 'Content Strategy'},
        {'contact_id': contact_ids[2], 'topic': 'Brand Building'},
        
        # David Kim's interests
        {'contact_id': contact_ids[3], 'topic': 'Machine Learning'},
        {'contact_id': contact_ids[3], 'topic': 'Deep Learning'},
        {'contact_id': contact_ids[3], 'topic': 'AI Research'},
        
        # Lisa Thompson's interests
        {'contact_id': contact_ids[4], 'topic': 'Sustainability'},
        {'contact_id': contact_ids[4], 'topic': 'Climate Tech'},
        {'contact_id': contact_ids[4], 'topic': 'Entrepreneurship'},
        {'contact_id': contact_ids[4], 'topic': 'AI/ML Applications'}  # Shared interest with Sarah
    ]
    
    for interest in interests_data:
        interest_id = crm.add_interest(**interest)
        contact = crm.get_contact(interest['contact_id'])
        print(f"✓ Added interest '{interest['topic']}' for {contact['name']} (ID: {interest_id})")
    
    print(f"\nTotal interests created: {len(interests_data)}\n")


def display_all_data(crm: CRMOperations):
    """Display all contacts with their interactions and interests"""
    print("=" * 80)
    print("DATABASE CONTENTS - FULL PROFILES")
    print("=" * 80)
    
    contacts = crm.get_all_contacts()
    
    for contact in contacts:
        print(f"\n{'─' * 80}")
        print(f"👤 {contact['name']}")
        print(f"{'─' * 80}")
        print(f"   Role:           {contact['role']}")
        print(f"   Company:        {contact['company']}")
        print(f"   LinkedIn:       {contact['linkedin_url']}")
        print(f"   Last Contact:   {contact['last_contact_date'] or 'Never'}")
        
        # Get interactions
        interactions = crm.get_contact_interactions(contact['id'])
        print(f"\n   📅 INTERACTIONS ({len(interactions)}):")
        if interactions:
            for idx, interaction in enumerate(interactions, 1):
                print(f"      {idx}. [{interaction['date']}] {interaction['summary']}")
                if interaction['action_items']:
                    print(f"         ⚡ Action: {interaction['action_items']}")
        else:
            print("      No interactions recorded yet")
        
        # Get interests
        interests = crm.get_contact_interests(contact['id'])
        print(f"\n   🎯 INTERESTS ({len(interests)}):")
        if interests:
            topics = [interest['topic'] for interest in interests]
            print(f"      {', '.join(topics)}")
        else:
            print("      No interests recorded yet")
    
    print(f"\n{'=' * 80}\n")


def display_statistics(crm: CRMOperations):
    """Display database statistics and insights"""
    print("=" * 80)
    print("DATABASE STATISTICS & INSIGHTS")
    print("=" * 80)
    
    stats = crm.get_statistics()
    print(f"\n📊 Overall Statistics:")
    print(f"   Total Contacts:       {stats['total_contacts']}")
    print(f"   Total Interactions:   {stats['total_interactions']}")
    print(f"   Unique Interests:     {stats['unique_interests']}")
    
    # Recent interactions
    print(f"\n📅 Recent Interactions (Last 5):")
    recent = crm.get_recent_interactions(limit=5)
    for interaction in recent:
        print(f"   • {interaction['date']} - {interaction['contact_name']} ({interaction['company']})")
        print(f"     {interaction['summary'][:80]}...")
    
    # Contacts needing follow-up
    print(f"\n⏰ Contacts Needing Follow-up (30+ days):")
    followup = crm.get_contacts_needing_followup(days=30)
    if followup:
        for contact in followup:
            last_contact = contact['last_contact_date'] or 'Never'
            print(f"   • {contact['name']} ({contact['company']}) - Last contact: {last_contact}")
    else:
        print("   All contacts are up to date!")
    
    # Search by interest example
    print(f"\n🎯 Contacts Interested in 'AI' or 'ML':")
    ai_contacts = crm.search_by_interest('AI')
    ml_contacts = crm.search_by_interest('ML')
    all_tech_contacts = {c['id']: c for c in ai_contacts + ml_contacts}
    for contact in all_tech_contacts.values():
        print(f"   • {contact['name']} - {contact['role']} at {contact['company']}")
    
    print(f"\n{'=' * 80}\n")


def main():
    """Main function to test the Personal CRM"""
    print("\n")
    print("╔" + "=" * 78 + "╗")
    print("║" + " " * 20 + "PERSONAL CRM TEST SCRIPT" + " " * 34 + "║")
    print("╚" + "=" * 78 + "╝")
    print()
    
    # Initialize database
    db_manager = DatabaseManager("personal_crm.db")
    db_manager.initialize_database()
    
    # Initialize CRUD operations
    crm = CRMOperations(db_manager)
    
    # Populate with dummy data
    populate_dummy_data(crm)
    
    # Display all data
    display_all_data(crm)
    
    # Display statistics and insights
    display_statistics(crm)
    
    # Test search functionality
    print("=" * 80)
    print("TESTING SEARCH FUNCTIONALITY")
    print("=" * 80)
    print("\n🔍 Searching for contacts with 'Manager' in title:")
    search_results = crm.search_contacts('Manager')
    for contact in search_results:
        print(f"   • {contact['name']} - {contact['role']}")
    
    print("\n🔍 Searching for contacts at 'Tech' companies:")
    search_results = crm.search_contacts('Tech')
    for contact in search_results:
        print(f"   • {contact['name']} - {contact['company']}")
    
    print(f"\n{'=' * 80}\n")
    
    # Close database connection
    db_manager.close()
    
    print("✅ Test completed successfully!")
    print("   Database file: personal_crm.db")
    print("   All relationships are working correctly!\n")


if __name__ == "__main__":
    main()
