import os
os.environ["SDL_VIDEODRIVER"] = "dummy"

import importlib.util
from pathlib import Path
import pygame

source = Path(__file__).parent / "tulip_bouquet (1).py"

spec = importlib.util.spec_from_file_location("bouquet_source", source)
bouquet = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bouquet)

pygame.init()

try:
    pygame.display.set_mode((1, 1))

        print("Создаём букет...")
            image = bouquet.Painter(
                    bouquet.WIDTH,
                            bouquet.HEIGHT
                                ).draw()

                                    output = Path(__file__).parent / "bouquet.png"
                                        pygame.image.save(image, str(output))

                                            print("Букет успешно создан!")

                                            finally:
                                                pygame.quit()
