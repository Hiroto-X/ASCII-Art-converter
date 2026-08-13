\# ASCII Art Converter



A simple Python project that converts images into ASCII art and lets you play around with the output directly from the terminal.



I made this project while learning Python because I wanted to build something practical instead of only doing small exercises and following tutorials.



\## Features



\* Choose an image and convert it to grayscale

\* Change the ASCII resolution

\* Choose between different character sets

\* Create your own custom character set

\* Adjust image contrast

\* Invert the image

\* Preview the ASCII art directly in the terminal

\* Save the generated ASCII art as a `.txt` file



\### Character Sets



```text

Simple    → @#\*+.

Standard  → @#$%\*+=-.

Detailed  → █▓▒░@#$%\*+=-.

```



You can also enter your own characters and create a custom character set.



\## Installation



\### 1. Clone the repository



```bash

git clone https://github.com/Hiroto-X/ASCII-Art-converter.git

```



\### 2. Go into the project folder



```bash

cd ASCII-Art-converter

```



\### 3. Install the required library



This project uses \*\*Pillow\*\* for image processing.



```bash

pip install Pillow

```



\### 4. Run the program



```bash

python image.py

```



That's it. The program will open in the terminal and show you a menu with the available options.



\## How It Works



The image is first converted to grayscale using Pillow's `L` image mode.



This is important because the ASCII characters are selected based on the brightness of each pixel.



Each pixel has a brightness value between `0` and `255`. The program uses this value to choose a character from the selected character set.



```text

Darker pixel   → denser character

Brighter pixel → lighter character / space

```



The image is then resized to the resolution you choose before being converted into ASCII.



Using the original image resolution would produce a very large ASCII output that would be difficult to view in a terminal or most ASCII art viewers.



For the Python terminal, I usually recommend a resolution around \*\*50–70\*\*, depending on the image and terminal size.



If you want to view larger ASCII art more comfortably, you can use an ASCII art viewer and increase the resolution to around \*\*200\*\*.



\### Important: Select a Character Set



The character set is empty by default.



Before generating your ASCII art, make sure you select one of the available character sets or create a custom one.



Otherwise, the program will raise an error when you try to generate the image.



\## Example



The repository contains a few example images and generated `.txt` files that you can use to test the program.



\### Changing Contrast



You can increase or decrease the contrast of the image before generating the ASCII art:



```text

\[3] Change Contrast

```



\### Using Your Own Image



You can use your own image by selecting:



```text

\[0] Choose Image

```



Then enter the image filename or provide the path to the image.



If you enter only the filename, make sure the image is located in the same directory as the project.



\### Example Output



### Example Output

![ASCII Art Before and After](ascii_dog_before_after.png)



This example output is generated with 150x150 resolution viewing in ascii art viewing website.



\## Requirements



\* Python 3.x

\* Pillow



\## Built With



\* Python

\* Pillow



\## Why I Made This



I made this project while learning Python because I wanted to build something practical instead of only following tutorials.



It helped me practice things like:



\* Loops

\* Functions

\* User input

\* File handling

\* Working with images

\* Using an external Python library



It's still a work in progress, and I'll probably add more features as I learn.



\## Project Structure



```text

ASCII-Art-converter/

│

├── image.py

├── README.md

│

├── R.jpg

├── dog.jpg

├── hiroto.png

│

└── long_nose_dog.txt

```



The image and `.txt` files are included as example inputs and generated outputs.



\## Author



\*\*Hiroto-X\*\*



GitHub: https://github.com/Hiroto-X



