/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_strdup.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: jyammine <jyammine@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/11 13:18:58 by jyammine          #+#    #+#             */
/*   Updated: 2026/11/11 13:31:57 by jyammine         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "libft.h"

char	*ft_strdup(const char *s)
{
	char	*dup;
	size_t	len;
	size_t	i;

	len = 0;
	while (s[len])
		len++;
	dup = (char *)malloc(len + 1);
	if (!dup)
		return (NULL);
	i = 0;
	while (i < len)
	{
		dup[i] = s[i];
		i++;
	}
	dup[i] = '\0';
	return (dup);
}

/*
void	check(int test_num, const char *src, const char *desc)
{
	char	*ft_res;
	char	*std_res;

	ft_res = ft_strdup(src);
	std_res = strdup(src);
	if (ft_res != NULL && ft_res != src && strcmp(ft_res, std_res) == 0)
		printf("[OK] Test %d: %s (\"%s\")\n", test_num, desc, ft_res);
	else
		printf("[KO] Test %d: %s (ft: \"%s\" | std: \"%s\")\n",
			test_num, desc, ft_res, std_res);
	free(ft_res);
	free(std_res);
}

int	main(void)
{
	char	*dup;

	//Standard string
	check(1, "42 cursus", "Basic string duplication");

	//Empty string "" (must allocate 1 byte containing '\0')
	check(2, "", "Empty string");

	//Single character
	check(3, "A", "Single character");

	//String with spaces and special characters
	check(4, "Hello\tWorld\n!@#$%^&*()", "Special characters and whitespace");

	//Verify deep copy (modifying duplicate does NOT affect original)
	dup = ft_strdup("immutable");
	dup[0] = 'X';
	if (strcmp(dup, "Xmmutable") == 0)
		printf("[OK] Test 5: Separate memory address verified\n");
	else
		printf("[KO] Test 5: Separate memory address failed\n");
	free(dup);

	return (0);
}
*/