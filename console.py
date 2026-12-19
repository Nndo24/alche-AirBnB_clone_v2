#!/usr/bin/python3
"""Command interpreter for hbnb clone."""
import cmd
from models import storage
from models.base_model import BaseModel
from models.user import User
from models.state import State
from models.city import City
from models.amenity import Amenity
from models.place import Place
from models.review import Review


class HBNBCommand(cmd.Cmd):
    """Command interpreter class."""

    prompt = '(hbnb) '
    classes = {
        'BaseModel': BaseModel,
        'User': User,
        'State': State,
        'City': City,
        'Amenity': Amenity,
        'Place': Place,
        'Review': Review
    }

    def do_quit(self, arg):
        """Quit command to exit."""
        return True

    def do_EOF(self, arg):
        """Exit on EOF."""
        print('')
        return True

    def emptyline(self):
        """Do nothing on empty line."""
        pass

    def do_create(self, arg):
        """Create a new instance with optional parameters."""
        args = arg.split()
        if len(args) == 0:
            print('** class name missing **')
            return
        if args[0] not in HBNBCommand.classes:
            print("** class doesn't exist **")
            return
        obj = HBNBCommand.classes[args[0]]()
        for param in args[1:]:
            if '=' not in param:
                continue
            key, value = param.split('=', 1)
            if not key or not value:
                continue
            if value.startswith('"'):
                if len(value) < 2 or not value.endswith('"'):
                    continue
                value = value[1:-1]
                value = value.replace('\\"', '"')
                value = value.replace('_', ' ')
                setattr(obj, key, value)
            else:
                try:
                    if '.' in value:
                        setattr(obj, key, float(value))
                    else:
                        setattr(obj, key, int(value))
                except ValueError:
                    continue
        obj.save()
        print(obj.id)

    def do_show(self, arg):
        """Print string representation of an instance."""
        args = arg.split()
        if len(args) == 0:
            print('** class name missing **')
            return
        if args[0] not in HBNBCommand.classes:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print('** instance id missing **')
            return
        key = '{}.{}'.format(args[0], args[1])
        obj = storage.all().get(key)
        if obj is None:
            print('** no instance found **')
        else:
            print(obj)

    def do_destroy(self, arg):
        """Delete an instance by class name and id."""
        args = arg.split()
        if len(args) == 0:
            print('** class name missing **')
            return
        if args[0] not in HBNBCommand.classes:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print('** instance id missing **')
            return
        key = '{}.{}'.format(args[0], args[1])
        obj = storage.all().get(key)
        if obj is None:
            print('** no instance found **')
        else:
            obj.delete()
            storage.save()

    def do_all(self, arg):
        """Print all instances, optionally filtered by class."""
        args = arg.split()
        if len(args) > 0:
            if args[0] not in HBNBCommand.classes:
                print("** class doesn't exist **")
                return
        if len(args) == 0:
            objs = storage.all().values()
        else:
            objs = storage.all(
                HBNBCommand.classes[args[0]]).values()
        print([str(obj) for obj in objs])

    def do_update(self, arg):
        """Update an instance attribute."""
        args = arg.split(None, 3)
        if len(args) == 0:
            print('** class name missing **')
            return
        if args[0] not in HBNBCommand.classes:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print('** instance id missing **')
            return
        key = '{}.{}'.format(args[0], args[1])
        obj = storage.all().get(key)
        if obj is None:
            print('** no instance found **')
            return
        if len(args) < 3:
            print('** attribute name missing **')
            return
        if len(args) < 4:
            print('** value missing **')
            return
        attr = args[2]
        val = args[3]
        if val.startswith('"') and val.endswith('"'):
            if len(val) >= 2:
                val = val[1:-1]
        try:
            if '.' in val:
                val = float(val)
            else:
                val = int(val)
        except ValueError:
            pass
        setattr(obj, attr, val)
        obj.save()

    def do_count(self, arg):
        """Retrieve the number of instances of a class."""
        args = arg.split()
        if len(args) == 0:
            print("** class doesn't exist **")
            return
        if args[0] not in HBNBCommand.classes:
            print("** class doesn't exist **")
            return
        objs = storage.all(HBNBCommand.classes[args[0]])
        print(len(objs))


if __name__ == '__main__':
    HBNBCommand().cmdloop()
