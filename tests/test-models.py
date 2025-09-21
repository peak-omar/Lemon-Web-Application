from django.test import TestCase
from restaurant.models import MenuItem

class MenuItemModelTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Create a sample menu item for testing
        cls.menu_item = MenuItem.objects.create(
            dish='Margherita Pizza',
            price=12.50,
            inventory=15
        )

    def test_menu_item_string_representation(self):
        """Test the string representation of a MenuItem."""
        self.assertEqual(str(self.menu_item), 'Margherita Pizza : 12.50')
