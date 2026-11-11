#include <stddef.h>
#include <unistd.h>

void	*ft_memchr(const void *s, int c, size_t n)
{
	size_t	i;
	unsigned char	*str;

	i = 0;
	str = (unsigned char *)s;
	while (i < n)
	{
		if (str[i] == (unsigned char)c)
			return (str + i);
		i++;
	}
	return (0);
}

#include <stdio.h>
#include <string.h>

void	check(int test_num, void *ft_res, void *std_res, const char *desc)
{
	if (ft_res == std_res)
		printf("[OK] Test %d: %s\n", test_num, desc);
	else
		printf("[KO] Test %d: %s (ft: %p | std: %p)\n",
			test_num, desc, ft_res, std_res);
}

int	main(void)
{
	const char		buf[] = "42\0cursus\xff_end";
	int				nums[] = {10, 20, 300, 40};

	// 1. Basic match
	check(1, ft_memchr(buf, '2', 14), memchr(buf, '2', 14),
		"Basic character match");

	// 2. Match at first byte (index 0)
	check(2, ft_memchr(buf, '4', 14), memchr(buf, '4', 14),
		"First byte match");

	// 3. Match at exact boundary (n - 1) vs out-of-bounds (n)
	check(3, ft_memchr(buf, '2', 2), memchr(buf, '2', 2),
		"Last checked byte (n = 2)");
	check(4, ft_memchr(buf, '2', 1), memchr(buf, '2', 1),
		"Target just outside n (n = 1)");

	// 4. Searching for null terminator
	check(5, ft_memchr(buf, '\0', 14), memchr(buf, '\0', 14),
		"Locate null byte");

	// 5. Searching PAST a null terminator (raw memory behavior)
	check(6, ft_memchr(buf, 'u', 14), memchr(buf, 'u', 14),
		"Match after null byte");

	// 6. Unsigned char overflow (c greater than 255)
	check(7, ft_memchr(buf, 'c' + 256, 14), memchr(buf, 'c' + 256, 14),
		"c + 256 unsigned char cast");

	// 7. Negative int / non-ASCII byte (0xFF / -1)
	check(8, ft_memchr(buf, -1, 14), memchr(buf, -1, 14),
		"Negative c (-1 matching 0xFF)");

	// 8. Zero length (n = 0) with NULL pointer (must NOT segfault)
	check(9, ft_memchr(NULL, 'a', 0), NULL,
		"NULL pointer with n = 0");

	// 9. Raw int array memory
	check(10, ft_memchr(nums, 44, sizeof(nums)),
		memchr(nums, 44, sizeof(nums)),
		"Search byte inside int array (300 == 0x012C, low byte 44)");

	return (0);
}