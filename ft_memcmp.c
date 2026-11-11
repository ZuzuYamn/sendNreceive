/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_memcmp.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: jyammine <jyammine@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/11 13:19:57 by jyammine          #+#    #+#             */
/*   Updated: 2026/11/11 13:31:31 by jyammine         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "libft.h"

int	ft_memcmp(const void *s1, const void *s2, size_t n)
{
	size_t				i;
	const unsigned char	*str1;
	const unsigned char	*str2;

	i = 0;
	str1 = (const unsigned char *)s1;
	str2 = (const unsigned char *)s2;
	while (i < n)
	{
		if (str1[i] != str2[i])
			return ((unsigned char)str1[i] - (unsigned char)str2[i]);
		i++;
	}
	return (0);
}

/*
int	same_sign(int a, int b)
{
	if (a == 0 && b == 0)
		return (1);
	if (a < 0 && b < 0)
		return (1);
	if (a > 0 && b > 0)
		return (1);
	return (0);
}

void	check(int test_num, int ft_res, int std_res, const char *desc)
{
	if (same_sign(ft_res, std_res))
		printf("[OK] Test %d: %s (ft: %d | std: %d)\n",
			test_num, desc, ft_res, std_res);
	else
		printf("[KO] Test %d: %s (ft: %d | std: %d)\n",
			test_num, desc, ft_res, std_res);
}

int	main(void)
{
	const char	b1[] = "42\0cursus_A";
	const char	b2[] = "42\0cursus_B";
	int			arr1[] = {1, 2, 3, 4};
	int			arr2[] = {1, 2, 9, 4};
	void		*null_ptr = NULL;

	//Identical buffers
	check(1, ft_memcmp("42cursus", "42cursus", 8),
		memcmp("42cursus", "42cursus", 8),
		"Identical strings");

	//Basic mismatch (s1 < s2 and s1 > s2)
	check(2, ft_memcmp("abc", "abd", 3),
		memcmp("abc", "abd", 3),
		"Mismatch at last byte (s1 < s2)");
	check(3, ft_memcmp("abd", "abc", 3),
		memcmp("abd", "abc", 3),
		"Mismatch at last byte (s1 > s2)");

	//Mismatch just outside boundary n
	check(4, ft_memcmp("abcX", "abcY", 3),
		memcmp("abcX", "abcY", 3),
		"Difference at index 3 ignored when n = 3");

	//Comparing PAST a null terminator (unlike strncmp)
	check(5, ft_memcmp(b1, b2, 11),
		memcmp(b1, b2, 11),
		"Mismatch after null byte ('A' vs 'B')");

	//Unsigned char cast test (0xFF = 255, must be > 0x7F = 127)
	check(6, ft_memcmp("\xff", "\x7f", 1),
		memcmp("\xff", "\x7f", 1),
		"Unsigned char comparison (0xFF vs 0x7F)");
	check(7, ft_memcmp("\x00", "\x80", 1),
		memcmp("\x00", "\x80", 1),
		"Null byte vs non-ASCII byte (0x00 vs 0x80)");

	//Zero length (n = 0) with completely different strings
	check(8, ft_memcmp("hello", "world", 0),
		memcmp("hello", "world", 0),
		"Zero length (n = 0) always returns 0");

	// 7. Zero length (n = 0) with NULL pointers (must NOT segfault)
	check(9, ft_memcmp(null_ptr, null_ptr, 0), 0,
		"NULL pointers with n = 0");

	// 8. Raw int array comparison
	check(10, ft_memcmp(arr1, arr2, sizeof(arr1)),
		memcmp(arr1, arr2, sizeof(arr1)),
		"Raw int array mismatch");

	return (0);
}
*/