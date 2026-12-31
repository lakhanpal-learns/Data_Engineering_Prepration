"""
Amazon: Nothing Stays Buried

Flatten a nested dictionary into a single-level dictionary.
Nested key paths are joined with dots.
"""


def the_deep_config(config: dict):
    result = {}

    def flatten(data, parent_key=""):
        for key, value in data.items():
            full_key = f"{parent_key}.{key}" if parent_key else key

            if isinstance(value, dict):
                flatten(value, full_key)
            else:
                result[full_key] = value

    flatten(config)
    return result


if __name__ == "__main__":
    config = {
        "debug": True,
        "server": {
            "host": "localhost",
            "port": 8080
        }
    }

    print(the_deep_config(config))
    # Output:
    # {
    #     "debug": True,
    #     "server.host": "localhost",
    #     "server.port": 8080
    # }
