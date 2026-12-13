import os

def get_line():
    # One bank detail only (the removed red collar), subject first,
    # sting last; 115 of the 120 characters the gate allows.
    return "My AI coworker works all night, reports only results, hasn't won once — I removed her red collar, not her optimism."

def main():
    o = os.getenv('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(o, exist_ok=True)
    with open(o + '/entry.txt', 'w') as fh:
        fh.write(get_line())

if __name__ == '__main__':
    main()
