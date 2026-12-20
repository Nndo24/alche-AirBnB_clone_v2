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
    prompt = "(hbnb) "
    classes = {
        "BaseModel": BaseModel, "User": User,
        "State": State, "City": City,
        "Amenity": Amenity, "Place": Place,
        "Review": Review
    }

    def do_quit(self, arg):
        """Quit command to exit."""
        return True

    def do_EOF(self, arg):
        """Exit on EOF."""
        print("")
        return True

    def emptyline(self):
        """Do nothing on empty line."""
        pass

    def do_create(self, arg):
        """Create new instance with optional parameters."""
        if not arg:
            print("** class name missing **")
            return
        parts = arg.split(None, 1)
        cls_name = parts[0]
        if cls_name not in HBNBCommand.classes:
            print("** class doesn't exist **")
            return
        obj = HBNBCommand.classes[cls_name]()
        rest = parts[1] if len(parts) > 1 else ""
        i = 0
        n = len(rest)
        while i < n:
            while i < n and rest[i] == " ":
                i += 1
            if i >= n:
                break
            start = i
            while i < n and rest[i] != "=" and rest[i] != " ":
                i += 1
            if i >= n or rest[i] != "=":
                while i < n and rest[i] != " ":
                    i += 1
                continue
            key = rest[start:i]
            i += 1
            if i < n and rest[i] == '"':
                i += 1
                chars = []
                closed = False
                while i < n:
                    if rest[i] == "\\" and i + 1 < n and \
                            rest[i + 1] == '"':
                        chars.append('"')
                        i += 2
                    elif rest[i] == '"':
                        closed = True
                        i += 1
                        break
                    else:
                        chars.append(rest[i])
                        i += 1
                if not closed:
                    continue
                val = "".join(chars).replace("_", " ")
                setattr(obj, key, val)
            else:
                vstart = i
                while i < n and rest[i] != " ":
                    i += 1
                token = rest[vstart:i]
                if "." in token:
                    try:
                        setattr(obj, key, float(token))
                    except ValueError:
                        pass
                else:
                    try:
                        setattr(obj, key, int(token))
                    except ValueError:
                        pass
        obj.save()
        print(obj.id)

    def do_show(self, arg):
        """Print string representation of an instance."""
        args = arg.split()
        if not args:
            print("** class name missing **")
            return
        if args[0] not in HBNBCommand.classes:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(args[0], args[1])
        obj = storage.all().get(key)
        if obj is None:
            print("** no instance found **")
        else:
            print(obj)

    def do_destroy(self, arg):
        """Delete an instance by class name and id."""
        args = arg.split()
        if not args:
            print("** class name missing **")
            return
        if args[0] not in HBNBCommand.classes:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(args[0], args[1])
        obj = storage.all().get(key)
        if obj is None:
            print("** no instance found **")
        else:
            obj.delete()
            storage.save()

    def do_all(self, arg):
        """Print all instances, optionally by class."""
        args = arg.split()
        if args and args[0] not in HBNBCommand.classes:
            print("** class doesn't exist **")
            return
        if not args:
            objs = storage.all().values()
        else:
            objs = storage.all(
                HBNBCommand.classes[args[0]]).values()
        print([str(obj) for obj in objs])

    def do_update(self, arg):
        """Update an instance attribute."""
        args = arg.split(None, 3)
        if not args:
            print("** class name missing **")
            return
        if args[0] not in HBNBCommand.classes:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(args[0], args[1])
        obj = storage.all().get(key)
        if obj is None:
            print("** no instance found **")
            return
        if len(args) < 3:
            print("** attribute name missing **")
            return
        if len(args) < 4:
            print("** value missing **")
            return
        attr = args[2]
        val = args[3]
        if val.startswith('"') and val.endswith('"') and \
                len(val) >= 2:
            val = val[1:-1]
        else:
            try:
                if "." in val:
                    val = float(val)
                else:
                    val = int(val)
            except ValueError:
                pass
        setattr(obj, attr, val)
        obj.save()

    def do_count(self, arg):
        """Retrieve number of instances of a class."""
        args = arg.split()
        if not args:
            print("** class doesn't exist **")
            return
        if args[0] not in HBNBCommand.classes:
            print("** class doesn't exist **")
            return
        objs = storage.all(HBNBCommand.classes[args[0]])
        print(len(objs))


if __name__ == "__main__":
    HBNBCommand().cmdloop()
