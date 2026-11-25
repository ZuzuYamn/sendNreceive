#include "ft_printf.h"

int	printchar(int c)
{
	char	s;

	s = (char)c;
	write(1, &s, 1);
	return (1);
}

int	printstr(char *s)
{
	if (!s)
		s = "(null)";
	ft_putstr_fd(s, 1);
	return (ft_strlen(s));
}

int	printnum(int n)
{
	int		len;
	char	*s;

	s = ft_itoa(n);
	if (!s)
		return (0);
	len = ft_strlen(s);
	ft_putstr_fd(s, 1);
	free(s);
	return (len);
}

int	printbase(unsigned long n, char *base)
{
	int		len;
	char	*s;

	s = ft_itobase(n, base);
	if (!s)
		return (0);
	len = ft_strlen(s);
	ft_putstr_fd(s, 1);
	free(s);
	return (len);
}

int	printptr(void *ptr)
{
	if (!ptr)
		return (printstr("(nil)"));
	ft_putstr_fd("0x", 1);
	return (2 + printbase((unsigned long)ptr, "0123456789abcdef"));
}