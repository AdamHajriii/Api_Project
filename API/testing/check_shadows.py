import sys
import os

print("sys.path:")
for path in sys.path:
    print(f"  {path}")

modules_to_check = ['app', 'db', 'schemas', 'models.user', 'resources.auth']

for mod_name in modules_to_check:
    try:
        mod = __import__(mod_name, fromlist=['*'])
        location = getattr(mod, '__file__', 'unknown')
        print(f"Module {mod_name} loaded from: {location}")
    except ImportError:
        print(f"Module {mod_name} could not be loaded")
