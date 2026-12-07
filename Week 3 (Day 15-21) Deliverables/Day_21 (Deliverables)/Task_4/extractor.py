import argparse
import json

#the 5 fields to pull out, each path goes box by box with dots
FIELDS = [
    "alert.id",
    "source.ip",
    "source.geo.country",
    "destination.port",
    "alert.rule.name",
]

def get_field(data, path):
    #open each box in the path one by one
    value = data
    for key in path.split("."):

        #C3: field missing in this json
        if not isinstance(value, dict) or key not in value:
            return "Not found"

        value = value[key]
    return value

def main():
    #read the json file name from the command line
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True)
    args = parser.parse_args()

    #C1: file does not exist
    try:
        with open(args.file) as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"{args.file}, file not found")
        return

    #C2: not a valid json file
    except json.JSONDecodeError:
        print(f"{args.file} is not a valid JSON file")
        return

    print(f"Fields from {args.file}")
    print("-" * 40)
    for path in FIELDS:
        print(f"{path:<20} {get_field(data, path)}")

if __name__ == "__main__":
    main()