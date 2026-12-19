#!/usr/bin/python3
"""Unit tests for console.py."""
import unittest
import os
from io import StringIO
from contextlib import redirect_stdout
from console import HBNBCommand
from models import storage
from models.state import State


class TestConsole(unittest.TestCase):
    """Tests for HBNBCommand."""

    def setUp(self):
        """Set up console and clean storage."""
        self.console = HBNBCommand()

    def tearDown(self):
        """Clean up objects."""
        self._clean_storage()

    def _clean_storage(self):
        """Delete all objects in safe order."""
        order = ['Review', 'Place', 'Amenity',
                 'City', 'State', 'User']
        for cls_name in order:
            objs = storage.all(cls_name)
            for obj in list(objs.values()):
                storage.delete(obj)
        try:
            storage.save()
        except Exception:
            pass

    def test_prompt(self):
        """Test prompt string."""
        self.assertEqual(HBNBCommand.prompt, '(hbnb) ')

    def test_emptyline(self):
        """Test emptyline does nothing."""
        self.assertIsNone(self.console.emptyline())

    def test_quit(self):
        """Test do_quit returns True."""
        self.assertTrue(self.console.do_quit(''))

    def test_eof(self):
        """Test do_EOF returns True."""
        with redirect_stdout(StringIO()):
            self.assertTrue(self.console.do_EOF(''))

    def test_create_missing_class(self):
        """Test create with no class."""
        with redirect_stdout(StringIO()) as out:
            self.console.do_create('')
        self.assertIn('** class name missing **', out.getvalue())

    def test_create_unknown_class(self):
        """Test create with unknown class."""
        with redirect_stdout(StringIO()) as out:
            self.console.do_create('Unknown')
        self.assertIn("** class doesn't exist **", out.getvalue())

    def test_create_state(self):
        """Test create State."""
        with redirect_stdout(StringIO()) as out:
            self.console.do_create('State')
        output = out.getvalue().strip()
        self.assertIn('State.' + output, storage.all())

    def test_create_state_params(self):
        """Test create State with name param."""
        with redirect_stdout(StringIO()):
            self.console.do_create('State name="California"')
        states = storage.all(State)
        self.assertEqual(len(states), 1)
        state = list(states.values())[0]
        self.assertEqual(state.name, 'California')

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     'DB mode requires valid foreign keys')
    def test_create_place_params(self):
        """Test create Place with params."""
        cmd = (
            'Place city_id="0001" name="My_little_house" '
            'number_rooms=4 latitude=37.77'
        )
        with redirect_stdout(StringIO()):
            self.console.do_create(cmd)
        places = storage.all('Place')
        self.assertEqual(len(places), 1)
        place = list(places.values())[0]
        self.assertEqual(place.name, 'My little house')
        self.assertEqual(place.number_rooms, 4)
        self.assertAlmostEqual(place.latitude, 37.77)

    def test_create_invalid_param(self):
        """Test invalid param is skipped."""
        with redirect_stdout(StringIO()):
            self.console.do_create('State name="Texas" bad')
        states = storage.all(State)
        self.assertEqual(len(states), 1)
        self.assertEqual(list(states.values())[0].name, 'Texas')

    def test_show_missing_class(self):
        """Test show with no class."""
        with redirect_stdout(StringIO()) as out:
            self.console.do_show('')
        self.assertIn('** class name missing **', out.getvalue())

    def test_show_unknown_class(self):
        """Test show with unknown class."""
        with redirect_stdout(StringIO()) as out:
            self.console.do_show('Unknown 123')
        self.assertIn("** class doesn't exist **", out.getvalue())

    def test_show_missing_id(self):
        """Test show with missing id."""
        with redirect_stdout(StringIO()) as out:
            self.console.do_show('State')
        self.assertIn('** instance id missing **', out.getvalue())

    def test_show_no_instance(self):
        """Test show nonexistent instance."""
        with redirect_stdout(StringIO()) as out:
            self.console.do_show('State 9999')
        self.assertIn('** no instance found **', out.getvalue())

    def test_show_existing(self):
        """Test show existing instance."""
        obj = State(name='Oregon')
        obj.save()
        with redirect_stdout(StringIO()) as out:
            self.console.do_show('State ' + obj.id)
        self.assertIn(obj.id, out.getvalue())

    def test_destroy_existing(self):
        """Test destroy existing instance."""
        obj = State(name='Nevada')
        obj.save()
        with redirect_stdout(StringIO()):
            self.console.do_destroy('State ' + obj.id)
        self.assertNotIn('State.' + obj.id, storage.all())

    def test_destroy_no_instance(self):
        """Test destroy nonexistent."""
        with redirect_stdout(StringIO()) as out:
            self.console.do_destroy('State 9999')
        self.assertIn('** no instance found **', out.getvalue())

    def test_all_empty(self):
        """Test all when empty."""
        with redirect_stdout(StringIO()) as out:
            self.console.do_all('')
        self.assertIn('[]', out.getvalue())

    def test_all_unknown_class(self):
        """Test all with unknown class."""
        with redirect_stdout(StringIO()) as out:
            self.console.do_all('Nope')
        self.assertIn("** class doesn't exist **", out.getvalue())

    def test_all_state(self):
        """Test all State."""
        obj = State(name='Maine')
        obj.save()
        with redirect_stdout(StringIO()) as out:
            self.console.do_all('State')
        self.assertIn(obj.id, out.getvalue())

    def test_update_missing_class(self):
        """Test update missing class."""
        with redirect_stdout(StringIO()) as out:
            self.console.do_update('')
        self.assertIn('** class name missing **', out.getvalue())

    def test_update_missing_id(self):
        """Test update missing id."""
        with redirect_stdout(StringIO()) as out:
            self.console.do_update('State')
        self.assertIn('** instance id missing **', out.getvalue())

    def test_update_missing_attr(self):
        """Test update missing attribute."""
        obj = State(name='Iowa')
        obj.save()
        with redirect_stdout(StringIO()) as out:
            self.console.do_update('State ' + obj.id)
        self.assertIn('** attribute name missing **', out.getvalue())

    def test_update_missing_value(self):
        """Test update missing value."""
        obj = State(name='Ohio')
        obj.save()
        with redirect_stdout(StringIO()) as out:
            self.console.do_update('State ' + obj.id + ' name')
        self.assertIn('** value missing **', out.getvalue())

    def test_update_existing(self):
        """Test update existing State name."""
        obj = State(name='Kansas')
        obj.save()
        with redirect_stdout(StringIO()):
            self.console.do_update(
                'State ' + obj.id + ' name "Missouri"')
        updated = storage.all().get('State.' + obj.id)
        self.assertEqual(updated.name, 'Missouri')

    def test_count_unknown(self):
        """Test count unknown class."""
        with redirect_stdout(StringIO()) as out:
            self.console.do_count('Unknown')
        self.assertIn("** class doesn't exist **", out.getvalue())

    def test_count_state(self):
        """Test count State."""
        State(name='Utah').save()
        with redirect_stdout(StringIO()) as out:
            self.console.do_count('State')
        self.assertIn('1', out.getvalue())


if __name__ == '__main__':
    unittest.main()
