#ifndef FT_PRINTF_H
#	define FT_PRINTF_H

# include "libft/libft.h"
# include "stdarg.h"
# include "stdlib.h"
# include <unistd.h>

int		ft_printf(const char *format, ...);
int		printchar(int c);
int		printstr(char *s);
int		printnum(int i);
int		printbase(unsigned long num, char *base);
int		printptr(void *ptr);
char	*ft_itobase(unsigned long nbr, char *bar_to);

#endif