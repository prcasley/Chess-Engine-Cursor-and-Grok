#!/usr/bin/env python3
"""
Icon Creator for Chess Engine Casley
Creates application icons and assets.
"""

from PIL import Image, ImageDraw, ImageFont
import os


def create_chess_icon(size=(256, 256)):
    """Create a chess icon with a crown and chess pieces."""
    # Create a new image with transparent background
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Colors
    gold = (255, 215, 0)
    dark_gold = (184, 134, 11)
    shadow = (50, 50, 50, 100)

    # Ensure minimum size to avoid coordinate issues
    if size[0] < 32 or size[1] < 32:
        # For very small sizes, just create a simple colored square
        draw.rectangle((0, 0, size[0], size[1]), fill=gold)
        return img

    # Draw a circular background
    center = (size[0] // 2, size[1] // 2)
    radius = max(10, min(size) // 2 - 10)  # Ensure minimum radius

    # Shadow (offset by 3 pixels for small icons)
    shadow_offset = min(3, radius // 3)
    shadow_radius = radius + shadow_offset

    # Ensure valid coordinates
    shadow_left = max(0, center[0] - shadow_radius)
    shadow_top = max(0, center[1] - shadow_radius)
    shadow_right = min(size[0], center[0] + shadow_radius)
    shadow_bottom = min(size[1], center[1] + shadow_radius)

    if shadow_right > shadow_left and shadow_bottom > shadow_top:
        draw.ellipse((shadow_left, shadow_top, shadow_right, shadow_bottom), fill=shadow)

    # Main circle - ensure valid coordinates
    circle_left = max(0, center[0] - radius)
    circle_top = max(0, center[1] - radius)
    circle_right = min(size[0], center[0] + radius)
    circle_bottom = min(size[1], center[1] + radius)

    if circle_right > circle_left and circle_bottom > circle_top:
        draw.ellipse((circle_left, circle_top, circle_right, circle_bottom),
                    fill=gold, outline=dark_gold, width=max(1, radius // 20))

    # Draw a crown in the center
    crown_width = radius * 1.2
    crown_height = radius * 0.8

    # Crown base
    crown_points = [
        (center[0] - crown_width//2, center[1] + crown_height//4),
        (center[0] - crown_width//3, center[1] - crown_height//2),
        (center[0] - crown_width//6, center[1] + crown_height//4),
        (center[0], center[1] - crown_height//3),
        (center[0] + crown_width//6, center[1] + crown_height//4),
        (center[0] + crown_width//3, center[1] - crown_height//2),
        (center[0] + crown_width//2, center[1] + crown_height//4),
        (center[0] + crown_width//3, center[1] + crown_height//2),
        (center[0] - crown_width//3, center[1] + crown_height//2),
    ]

    draw.polygon(crown_points, fill=dark_gold)

    # Crown spikes
    spike_height = crown_height * 0.6
    spike_width = crown_width * 0.15

    for i in [-1, 0, 1]:
        spike_x = center[0] + i * crown_width * 0.25
        spike_points = [
            (spike_x - spike_width//2, center[1] - crown_height//2),
            (spike_x, center[1] - crown_height//2 - spike_height),
            (spike_x + spike_width//2, center[1] - crown_height//2),
        ]
        draw.polygon(spike_points, fill=dark_gold)

    # Add jewels to the crown
    jewel_positions = [
        (center[0] - crown_width//3, center[1] - crown_height//3),
        (center[0], center[1] - crown_height//4),
        (center[0] + crown_width//3, center[1] - crown_height//3),
    ]

    for jewel_pos in jewel_positions:
        jewel_size = min(8, radius // 8)  # Scale jewel size with icon size
        jewel_left = max(0, jewel_pos[0] - jewel_size)
        jewel_top = max(0, jewel_pos[1] - jewel_size)
        jewel_right = min(size[0], jewel_pos[0] + jewel_size)
        jewel_bottom = min(size[1], jewel_pos[1] + jewel_size)

        if jewel_right > jewel_left and jewel_bottom > jewel_top:
            draw.ellipse((jewel_left, jewel_top, jewel_right, jewel_bottom),
                        fill=(255, 0, 0))

    # Draw chess pieces around the crown
    piece_size = 20
    piece_positions = [
        (center[0] - radius * 0.7, center[1] - radius * 0.7),  # Top-left
        (center[0] + radius * 0.7, center[1] - radius * 0.7),  # Top-right
        (center[0] - radius * 0.7, center[1] + radius * 0.7),  # Bottom-left
        (center[0] + radius * 0.7, center[1] + radius * 0.7),  # Bottom-right
    ]

    chess_symbols = ['♔', '♕', '♖', '♗']  # King, Queen, Rook, Bishop

    try:
        # Try to use a chess font
        font = ImageFont.truetype("seguisym.ttf", piece_size * 2)
    except:
        try:
            # Fallback to default font
            font = ImageFont.load_default()
        except:
            font = None

    for i, pos in enumerate(piece_positions):
        if i < len(chess_symbols):
            symbol = chess_symbols[i]
            if font:
                # Get text bounding box
                bbox = draw.textbbox((0, 0), symbol, font=font)
                text_width = bbox[2] - bbox[0]
                text_height = bbox[3] - bbox[1]

                # Center the text
                text_x = pos[0] - text_width // 2
                text_y = pos[1] - text_height // 2

                draw.text((text_x, text_y), symbol, fill=(0, 0, 0), font=font)
            else:
                # Fallback: draw a simple shape with valid coordinates
                piece_left = max(0, pos[0] - piece_size//2)
                piece_top = max(0, pos[1] - piece_size//2)
                piece_right = min(size[0], pos[0] + piece_size//2)
                piece_bottom = min(size[1], pos[1] + piece_size//2)

                if piece_right > piece_left and piece_bottom > piece_top:
                    draw.ellipse((piece_left, piece_top, piece_right, piece_bottom),
                               fill=(0, 0, 0))

    return img


def create_app_icon():
    """Create application icon in multiple sizes."""
    sizes = [16, 32, 48, 64, 128, 256]

    # Create icons directory if it doesn't exist
    icons_dir = "icons"
    os.makedirs(icons_dir, exist_ok=True)

    print("Creating chess engine icons...")

    for size in sizes:
        icon = create_chess_icon((size, size))
        icon_path = os.path.join(icons_dir, f"chess_icon_{size}x{size}.png")
        icon.save(icon_path, "PNG")
        print(f"✓ Created {icon_path}")

    # Create ICO file (Windows icon)
    try:
        # Create a multi-size ICO file
        icon_sizes = [16, 32, 48, 64]
        icons = []
        for size in icon_sizes:
            icon = create_chess_icon((size, size))
            icons.append(icon)

        # Save as ICO
        ico_path = os.path.join(icons_dir, "chess_icon.ico")
        icons[0].save(ico_path, format='ICO', sizes=[(s, s) for s in icon_sizes])
        print(f"✓ Created {ico_path}")
    except Exception as e:
        print(f"⚠ Could not create ICO file: {e}")

    # Create ICNS file (macOS icon) - simplified
    try:
        icon_512 = create_chess_icon((512, 512))
        icns_path = os.path.join(icons_dir, "chess_icon.icns")
        # Note: PIL doesn't support ICNS directly, this would need additional libraries
        print(f"ℹ ICNS creation requires additional libraries")
    except Exception as e:
        print(f"⚠ Could not create ICNS file: {e}")

    print("\n🎉 Icon creation complete!")
    print(f"All icons saved to: {os.path.abspath(icons_dir)}")


def create_splash_screen():
    """Create a splash screen image."""
    width, height = 600, 400

    # Create image
    img = Image.new('RGBA', (width, height), (44, 62, 80, 255))  # Dark blue background
    draw = ImageDraw.Draw(img)

    # Title
    try:
        title_font = ImageFont.truetype("arial.ttf", 48)
        subtitle_font = ImageFont.truetype("arial.ttf", 24)
    except:
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()

    # Draw title
    title_text = "Chess Engine Casley"
    title_bbox = draw.textbbox((0, 0), title_text, font=title_font)
    title_width = title_bbox[2] - title_bbox[0]
    title_x = (width - title_width) // 2
    title_y = height // 2 - 80

    draw.text((title_x, title_y), title_text, fill=(255, 255, 255), font=title_font)

    # Draw subtitle
    subtitle_text = "Advanced Chess AI with Multiplayer Support"
    subtitle_bbox = draw.textbbox((0, 0), subtitle_text, font=subtitle_font)
    subtitle_width = subtitle_bbox[2] - subtitle_bbox[0]
    subtitle_x = (width - subtitle_width) // 2
    subtitle_y = title_y + 60

    draw.text((subtitle_x, subtitle_y), subtitle_text, fill=(255, 255, 255), font=subtitle_font)

    # Draw version
    version_text = "v2.0"
    version_bbox = draw.textbbox((0, 0), version_text, font=subtitle_font)
    version_width = version_bbox[2] - version_bbox[0]
    version_x = (width - version_width) // 2
    version_y = subtitle_y + 40

    draw.text((version_x, version_y), version_text, fill=(52, 152, 219), font=subtitle_font)

    # Draw chess pieces decoration
    pieces = ['♔', '♕', '♖', '♗', '♘', '♙']
    piece_spacing = width // (len(pieces) + 1)

    for i, piece in enumerate(pieces):
        piece_x = piece_spacing * (i + 1)
        piece_y = height - 80
        draw.text((piece_x, piece_y), piece, fill=(255, 255, 255), font=subtitle_font)

    return img


def create_assets():
    """Create all application assets."""
    print("🎨 Creating Chess Engine Casley Assets")
    print("=" * 50)

    # Create icons
    create_app_icon()

    # Create splash screen
    print("\nCreating splash screen...")
    splash = create_splash_screen()
    splash_path = os.path.join("icons", "splash_screen.png")
    splash.save(splash_path, "PNG")
    print(f"✓ Created {splash_path}")

    print("\n🎉 Asset creation complete!")
    print("\nAssets created:")
    print("• Application icons (16x16 to 256x256 PNG)")
    print("• Windows ICO file")
    print("• Splash screen image")
    print("\nTo use the icon with your application:")
    print("• Copy chess_icon.ico to your project root")
    print("• Set it as the window icon in your GUI application")


if __name__ == "__main__":
    create_assets()
