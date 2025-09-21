from django.test import TestCase
from restaurant.models import MenuItem

class MenuItemViewTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Create test menu items
        MenuItem.objects.create(dish='Margherita Pizza', price=12.50, inventory=15)
        MenuItem.objects.create(dish='Caesar Salad', price=7.00, inventory=30)

    def test_menu_items_list_view(self):
        """Test that the menu list view returns menu items correctly."""
        response = self.client.get('/menu/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Margherita Pizza')
        self.assertContains(response, 'Caesar Salad')
