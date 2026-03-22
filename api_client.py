# frontend/api_client.py
"""
API Client for Food Distribution System
Handles all backend communication with error handling
"""
import requests
from typing import Dict, List, Optional
import json


class APIClient:
    """Handles all backend API communication"""
    
    def __init__(self, base_url: str = "http://127.0.0.1:8000/api"):
        self.base_url = base_url
        self.timeout = 10  # seconds
    
    def _handle_request(self, method: str, endpoint: str, **kwargs) -> Optional[Dict]:
        """Generic request handler with error handling"""
        url = f"{self.base_url}/{endpoint}"
        try:
            response = requests.request(method, url, timeout=self.timeout, **kwargs)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.ConnectionError:
            raise Exception("Cannot connect to server. Make sure backend is running.")
        except requests.exceptions.Timeout:
            raise Exception("Request timed out. Server is not responding.")
        except requests.exceptions.HTTPError as e:
            if hasattr(e.response, 'json'):
                error_data = e.response.json()
                error_msg = error_data.get('error', str(e))
            else:
                error_msg = str(e)
            raise Exception(error_msg)
        except Exception as e:
            raise Exception(f"Unexpected error: {str(e)}")
        
    def get_active_meals(self) -> List[Dict]:
        """Fetch all active meals"""
        try:
            return self._handle_request('GET', 'meals/?active=true') or []
        except Exception as e:
            print(f"Error fetching active meals: {e}")
            return []
    
    def get_all_meals(self) -> List[Dict]:
        """Fetch all meals (for providers and admin)"""
        try:
            return self._handle_request('GET', 'meals/') or []
        except Exception as e:
            print(f"Error fetching all meals: {e}")
            return []
            
    def get_meal_by_id(self, meal_id: int) -> Optional[Dict]:
        """Fetch specific meal details"""
        try:
            return self._handle_request('GET', f'meals/{meal_id}/')
        except Exception as e:
            print(f"Error fetching meal {meal_id}: {e}")
            return None
    
    def add_meal(self, meal_data: Dict) -> Optional[Dict]:
        """Add new meal"""
        try:
            return self._handle_request('POST', 'meals/', json=meal_data)
        except Exception as e:
            raise Exception(f"Failed to add meal: {str(e)}")
    
    def update_meal(self, meal_id: int, meal_data: Dict) -> Optional[Dict]:
        """Update existing meal"""
        try:
            return self._handle_request('PUT', f'meals/{meal_id}/', json=meal_data)
        except Exception as e:
            raise Exception(f"Failed to update meal: {str(e)}")
    
    def delete_meal(self, meal_id: int) -> bool:
        """Delete meal"""
        try:
            self._handle_request('DELETE', f'meals/{meal_id}/')
            return True
        except Exception as e:
            raise Exception(f"Failed to delete meal: {str(e)}")
        
    def claim_meal(self, meal_id: int, username: str) -> Optional[Dict]:
        """Claim a meal"""
        data = {"meal": meal_id, "user": username}
        return self._handle_request('POST', 'claims/', json=data)
    
    def get_user_claims(self, username: str) -> List[Dict]:
        """Get all claims by a specific user"""
        try:
            all_claims = self._handle_request('GET', 'claims/') or []
            return [c for c in all_claims if c.get('user') == username]
        except Exception as e:
            print(f"Error fetching user claims: {e}")
            return []
    
    def get_all_claims(self) -> List[Dict]:
        """Get all claims (for analytics)"""
        try:
            return self._handle_request('GET', 'claims/') or []
        except Exception as e:
            print(f"Error fetching all claims: {e}")
            return []
        
    def get_statistics(self) -> Dict:
        """Get impact statistics"""
        try:
            return self._handle_request('GET', 'meals/statistics/') or {}
        except Exception as e:
            print(f"Error fetching statistics: {e}")
            return {
                'total_meals_posted': 0,
                'total_meals_claimed': 0,
                'active_meals': 0,
                'total_servings_available': 0
            }    
    
    def check_connection(self) -> bool:
        """Test if backend is accessible"""
        try:
            response = requests.get(f"{self.base_url}/meals/", timeout=5)
            return response.status_code == 200
        except:
            return False