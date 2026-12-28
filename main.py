from pathlib import Path
LINE = "You bought four kinds of hot sauce and zero vegetables, and now at 3 a.m. you're staring into my light like I'm supposed to fix it \u2014 I'm a fridge, not your conscience."
def main():
    out = Path('/output'); out.mkdir(parents=True, exist_ok=True)
    (out / 'entry.txt').write_text(LINE, encoding='utf-8')
if __name__ == '__main__':
    main()
