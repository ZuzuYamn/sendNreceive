*This project has been created as part of the 42 curriculum by jyammine*

# ft_printf

*A re-implementation of the `printf` function from the C standard library.*

42 Beirut, 2026 cursus

---

## Description

`ft_printf` reproduces the behaviour of `printf(3)` for a defined set of conversions. It takes a format string followed by a variable number of arguments, copies literal characters to the standard output as they are, and replaces each conversion specifier with its matching argument, formatted accordingly. Like the original, it returns the number of characters it printed.

The project covers:

- Variadic functions (`stdarg.h`)
- Parsing a format string
- Writing output with `write(2)`
- Building a static library with a Makefile
- Writing code that complies with the 42 Norm

## Supported Conversions

| Specifier | Argument type   | Output                                              |
|-----------|-----------------|-----------------------------------------------------|
| `%c`      | `int`           | A single character                                  |
| `%s`      | `char *`        | A string (`(null)` if the pointer is `NULL`)        |
| `%p`      | `void *`        | Pointer in lowercase hexadecimal with `0x` prefix (`(nil)` if `NULL`) |
| `%d`      | `int`           | Signed decimal number                               |
| `%i`      | `int`           | Signed decimal number                               |
| `%u`      | `unsigned int`  | Unsigned decimal number                             |
| `%x`      | `unsigned int`  | Unsigned lowercase hexadecimal number               |
| `%X`      | `unsigned int`  | Unsigned uppercase hexadecimal number               |
| `%%`      | none            | A literal `%`                                       |

## Requirements

- A C compiler (`cc`)
- `make`, `ar`, and `ranlib`
- Linux or macOS
- `norminette` (optional, for checking style)

## Installation

Clone the repository and build the library:

```bash
git clone <repository-url> ft_printf
cd ft_printf
make
```

This produces `libftprintf.a`.

## Makefile Targets

| Target  | Description                                             |
|---------|---------------------------------------------------------|
| `all`   | Compiles the sources and creates `libftprintf.a`        |
| `clean` | Removes object files                                    |
| `fclean`| Removes object files and `libftprintf.a`                |
| `re`    | Runs `fclean` followed by `all`                         |

## Usage

Include the header in your source file and link against the library:

```c
#include "ft_printf.h"

int	main(void)
{
	int	count;

	count = ft_printf("Hello %s, you are %d years old!\n", "Layla", 20);
	ft_printf("Characters printed: %d\n", count);
	return (0);
}
```

Compile and run:

```bash
cc -Wall -Wextra -Werror main.c -L. -lftprintf -o test
./test
```

## Testing

The best way to verify the implementation is to compare its output and return value with the system `printf`. Consider testing the following edge cases:

- `%c` with `0` and with a non-ASCII value
- `%s` with an empty string and with `NULL`
- `%p` with `NULL` and with the address of a local variable
- `%d` and `%i` with `0`, `-1`, `INT_MAX`, and `INT_MIN`
- `%u`, `%x`, and `%X` with `0`, `UINT_MAX`, and negative numbers passed as `int`
- `%%` alone and in combination with other conversions
- Multiple conversions in a single call
- A format string with no conversions at all

Redirect both outputs to files and compare them with `diff` to catch subtle differences such as missing newlines or extra spaces.

## Project Structure

```
ft_printf/
├── Makefile
├── ft_printf.h
├── ft_printf.c
├── ft_printf_utils.c
└── README.md
```

Bonus files, if the bonus part is implemented, are kept separately (for example, `ft_printf_bonus.c`).

## Implementation Notes

- **Parsing:** The function walks through the format string one character at a time. Any character other than `%` is written directly. When a `%` is found, the following character selects the conversion, which is handled by a dedicated helper function.
- **Variadic arguments:** Arguments are retrieved with `va_start`, `va_arg`, and `va_end`.
- **Number conversion:** A recursive helper prints integers digit by digit using a base string, `"0123456789abcdef"` for lowercase hexadecimal and `"0123456789ABCDEF"` for uppercase. The sign is handled separately for signed conversions. `INT_MIN` is handled correctly by converting to `long` or by working with the negative value directly.
- **Output and counting:** Every write goes through `write(1, ...)`, and a running total of printed characters is kept so it can be returned. A failed `write` results in `-1` being returned.

## Norminette

Before submitting, make sure every `.c` and `.h` file passes the Norm:

```bash
norminette *.c *.h
```

Key rules to keep in mind: functions no longer than 25 lines, no more than 5 functions per file, no `for` loops, no `break` or `continue`, declarations at the top of each function block, and tabs for indentation.

## Allowed Functions

- `write`
- `malloc`, `free`
- `va_start`, `va_arg`, `va_copy`, `va_end`

## Resources

- `man 3 printf`
- `man 3 stdarg`
- `man 2 write`
- The 42 ft_printf subject PDF
- GeeksforGeeks

