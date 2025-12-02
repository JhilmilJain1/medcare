"""
Test doctor connection logic
"""
import requests
import json
import uuid

API_BASE_URL = "http://localhost:8000"

def test_scenario(scenario_name, payload):
    """Test a scenario"""
    print(f"\n{'='*80}")
    print(f"SCENARIO: {scenario_name}")
    print('='*80)
    print(f"Payload: {json.dumps(payload, indent=2)}")
    
    try:
        response = requests.post(
            f"{API_BASE_URL}/api/chat",
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"\n✅ Response received!")
            print(f"\nQuery: {result['query']}")
            print(f"Answer: {result['answer']}")
            print(f"Sources used: {result['sources_used']}")
            return True
        else:
            print(f"\n❌ ERROR: Status {response.status_code}")
            print(response.text)
            return False
            
    except Exception as e:
        print(f"\n❌ EXCEPTION: {e}")
        return False

print("\n" + "="*80)
print("TESTING DOCTOR CONNECTION LOGIC")
print("="*80)

session_id = str(uuid.uuid4())

# Test 1: User connected to doctor - should get normal answer
test_scenario(
    "User CONNECTED to doctor - asking about scheduling",
    {
        "session_id": session_id,
        "query": "How do I schedule an appointment?",
        "is_connected_to_doctor": True,
        "metadata": {"request_source": "postman"}
    }
)

# Test 2: User NOT connected to doctor - should get static message
test_scenario(
    "User NOT CONNECTED to doctor - asking about scheduling",
    {
        "session_id": session_id,
        "query": "How do I schedule an appointment?",
        "is_connected_to_doctor": False,
        "metadata": {"request_source": "postman"}
    }
)

# Test 3: User NOT connected to doctor - asking about booking
test_scenario(
    "User NOT CONNECTED to doctor - asking about booking",
    {
        "session_id": session_id,
        "query": "I want to book an appointment",
        "is_connected_to_doctor": False,
        "metadata": {"request_source": "postman"}
    }
)

# Test 4: User NOT connected to doctor - asking about rescheduling (should be blocked now)
test_scenario(
    "User NOT CONNECTED to doctor - asking about rescheduling (should be blocked)",
    {
        "session_id": session_id,
        "query": "How do I reschedule an appointment?",
        "is_connected_to_doctor": False,
        "metadata": {"request_source": "postman"}
    }
)

# Test 5: User NOT connected to doctor - asking about cancellation (should be blocked now)
test_scenario(
    "User NOT CONNECTED to doctor - asking about cancellation (should be blocked)",
    {
        "session_id": session_id,
        "query": "How do I cancel an appointment?",
        "is_connected_to_doctor": False,
        "metadata": {"request_source": "postman"}
    }
)

# Test 6: User CONNECTED to doctor - asking about rescheduling (should work)
test_scenario(
    "User CONNECTED to doctor - asking about rescheduling (should work)",
    {
        "session_id": session_id,
        "query": "How do I reschedule an appointment?",
        "is_connected_to_doctor": True,
        "metadata": {"request_source": "postman"}
    }
)

# Test 8: User CONNECTED to doctor - asking about cancellation (should work)
test_scenario(
    "User CONNECTED to doctor - asking about cancellation (should work)",
    {
        "session_id": session_id,
        "query": "How do I cancel an appointment?",
        "is_connected_to_doctor": True,
        "metadata": {"request_source": "postman"}
    }
)

# Test 7: Default behavior (field not provided - defaults to True)
test_scenario(
    "Default behavior - field not provided (should work)",
    {
        "session_id": session_id,
        "query": "How do I schedule an appointment?",
        "metadata": {"request_source": "postman"}
    }
)

print("\n" + "="*80)
print("TESTING COMPLETE")
print("="*80 + "\n")
