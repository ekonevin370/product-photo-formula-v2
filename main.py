import os

ENTRY = """FORMULA: '[PRODUCT + material/color/size], [ANGLE: 3/4 hero, eye-level], on [SURFACE: matte white seamless], [BACKGROUND: soft gradient #F7F7F7 to white], [LIGHTING: large softbox 45deg left, white fill card right, rim light behind], [CAMERA: 85mm, f/8, ISO 100, 1/125s, tripod], [STYLE: ultra-clean e-commerce, true color, tack-sharp label], [PROPS: 1-2 max, color-matched, out of focus], [SHADOW: soft contact shadow], centered, 20% negative space, 4:5 crop, no text, no watermark, no hands, no distortion, no extra logos.'
EXAMPLE: 'Matte black 350ml steel bottle with condensation droplets, 3/4 eye-level, on wet slate, pale grey gradient, softbox 45deg left + rim light, 85mm f/8 ISO 100, ultra-clean true color, one eucalyptus sprig, soft shadow, centered, 4:5.'"""


def main():
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
