/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_strnstr.c                                       :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: jyammine <jyammine@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/11 13:17:25 by jyammine          #+#    #+#             */
/*   Updated: 2026/11/11 13:33:17 by jyammine         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "libft.h"

char	*ft_strnstr(const char *big, const char *little, size_t len)
{
	size_t	i;
	size_t	j;

	if (little[0] == '\0')
		return ((char *)big);
	i = 0;
	while (i < len && big[i])
	{
		j = 0;
		while (big[i + j] == little[j] && (i + j) < len)
		{
			if (little[j + 1] == '\0')
				return ((char *)big + i);
			j++;
		}
		i++;
	}
	return (NULL);
}

/*
void	check(int test_num, char *ft_res, char *exp_res, const char *desc)
{
	if (ft_res == exp_res)
		printf("[OK] Test %d: %s (ft: %p | exp: %p)\n",
			test_num, desc, (void *)ft_res, (void *)exp_res);
	else
		printf("[KO] Test %d: %s (ft: %p | exp: %p)\n",
			test_num, desc, (void *)ft_res, (void *)exp_res);
}

int	main(void)
{
	const char	*haystack = "Foo Bar Baz";
	const char	*overlap = "aaabcabcd";
	const char	*with_null = "42\0cursus";

	//Basic match in the middle
	check(1, ft_strnstr(haystack, "Bar", 11), (char *)(haystack + 4),
		"Basic substring match");

	//Match at the very beginning (index 0)
	check(2, ft_strnstr(haystack, "Foo", 11), (char *)haystack,
		"Match at index 0");

	//Exact boundary match (len is just enough to include "Bar")
	check(3, ft_strnstr(haystack, "Bar", 7), (char *)(haystack + 4),
		"Exact len boundary (len = 7)");

	//Cut off by len by 1 byte ("Ba" fits in 6, but 'r' is at index 6)
	check(4, ft_strnstr(haystack, "Bar", 6), NULL,
		"Substring cut off by len (len = 6)");

	//Empty little string (must always return big, even when len = 0)
	check(5, ft_strnstr(haystack, "", 11), (char *)haystack,
		"Empty little string");
	check(6, ft_strnstr(haystack, "", 0), (char *)haystack,
		"Empty little string with len = 0");

	//Empty big string with non-empty little
	check(7, ft_strnstr("", "Bar", 5), NULL,
		"Empty big string");

	//Overlapping partial match ("aaabcabcd" searching for "abcd")
	check(8, ft_strnstr(overlap, "abcd", 9), (char *)(overlap + 5),
		"Overlapping partial prefix match");

	// 8. Must stop at null terminator (unlike memchr/memcmp)
	check(9, ft_strnstr(with_null, "cursus", 9), NULL,
		"Do not search past null byte");

	// 9. NULL big pointer with len = 0 (Francinette crash test)
	check(10, ft_strnstr(NULL, "fake", 0), NULL,
		"NULL big pointer with len = 0");

	// 10. len = -1 (wraps to SIZE_MAX)
	check(11, ft_strnstr(haystack, "Baz", -1), (char *)(haystack + 8),
		"len = -1 (SIZE_MAX edge case)");

	return (0);
}
*/