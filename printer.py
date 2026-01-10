from escpos.printer import Network
from PIL import Image
import os
import qrcode

class EscPosPrinter:
    def __init__(self, ip, port=9100):
        self.printer = Network(ip, port)

    def print_job(self, content):
        for item in content:
            if "text" in item:
                self._print_text(item["text"])
            elif "image" in item:
                self._print_image(item["image"])
            elif "qr" in item:
                self._print_qr(item["qr"])
            elif "barcode" in item:
                self._print_barcode(item["barcode"])
            elif "cut" in item:
                self.printer.cut()

        self.printer.close()

    def _print_text(self, cfg):
        self.printer.set(
            align=cfg.get("align", "left"),
            bold=cfg.get("bold", False),
            underline=cfg.get("underline", False),
            width=cfg.get("font_size", 1),
            height=cfg.get("font_size", 1),
            smooth=cfg.get("font_smoothing", False),
            custom_size=True if cfg.get("font_size", 1) > 1 else False
        )
        self.printer.text(cfg["value"] + "\n\n")
        self.printer.set_with_default()

    def _print_image(self, cfg):
        self.printer.set(
            align=cfg.get("align", "center"),
        )
        path = cfg["path"]
        if not os.path.exists(path):
            raise FileNotFoundError(path)

        img = Image.open(path)
        self.printer.image(img)

    def _print_qr(self, cfg):
        self.printer.set(
            align=cfg.get("align", "center"),
        )
        qr = qrcode.QRCode(
            version=None,
            error_correction=qrcode.constants.ERROR_CORRECT_M,
            box_size=cfg.get("size", "4"),
            border=2
        )

        qr.add_data(cfg["value"])
        qr.make(fit=True)

        img = qr.make_image(fill_color="black", back_color="white")
        img = img.convert("1")

        self.printer.image(img)
        self.printer.text("\n\n")

    def _print_barcode(self, cfg):
        self.printer.barcode(
            cfg["value"],
            cfg.get("type", "CODE128"),
            width=cfg.get("width", 2),
            height=cfg.get("height", 100),
            function_type="A",
            pos="BELOW" if cfg.get("human_readable", False) else "OFF"
        )
        self.printer.text("\n")
