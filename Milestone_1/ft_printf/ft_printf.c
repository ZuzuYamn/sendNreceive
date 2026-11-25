#include "ft_printf.h"

static int	helper(va_list *ap, char i)
{
	int	len;

	len = 0;
	if (i == 'c')
		len = printchar(va_arg(*ap, unsigned int));
	if (i == 's')
		len = printstr(va_arg(*ap, char *));
	if (i == 'p')
		len = printptr(va_arg(*ap, void *));
	if (i == 'd' || i == 'i')
		len = printnum(va_arg(*ap, int));
	if (i == 'u')
		len = printbase(va_arg(*ap, unsigned int), "0123456789");
	if (i == 'x')
		len = printbase(va_arg(*ap, unsigned int), "0123456789abcdef");
	if (i == 'X')
		len = printbase(va_arg(*ap, unsigned int), "0123456789ABCDEF");
	if (i == '%')
		len = printchar('%');
	return (len);
}

int	ft_printf(const char *format, ...)
{
	va_list	ap;
	int		total;

	va_start(ap, format);
	total = 0;
	while (*format)
	{
		if (*format == '%' && *(format + 1))
		{
			format++;
			total += helper(&ap, *format);
		}
		else if (*format != '%')
			total += printchar(*format);
		format++;
	}
	va_end(ap);
	return (total);
}