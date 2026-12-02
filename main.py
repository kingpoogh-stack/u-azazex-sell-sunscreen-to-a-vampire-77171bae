import os

def main():
    line = "Don't let eternal life ruin your social calendar; this total-block SPF 1000 lets any working vampire survive noon rooftop brunch without spontaneous combustion."
    
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    main()
