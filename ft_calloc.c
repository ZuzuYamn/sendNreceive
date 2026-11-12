/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_calloc.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: jyammine <jyammine@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/11 13:23:47 by jyammine          #+#    #+#             */
/*   Updated: 2026/11/11 16:26:09 by jyammine         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "libft.h"

void	*ft_calloc(size_t n, size_t size)
{
	unsigned char	*ptr;
	size_t			total;
	size_t			i;

	total = n * size;
	if (size != 0 && total / size != n)
		return (NULL);
	if (total == 0)
		total = 1;
	ptr = (unsigned char *)malloc(total);
	if (ptr == NULL)
		return (NULL);
	i = 0;
	while (i < total)
	{
		ptr[i] = 0;
		i++;
	}
	return ((void *)ptr);
}

// void	check(int test_num, int cond, const char *desc)
// {
// 	if (cond)
// 		printf("[OK] Test %d: %s\n", test_num, desc);
// 	else
// 		printf("[KO] Test %d: %s\n", test_num, desc);
// }

// int	main(void)
// {
// 	int		*arr_ft;
// 	int		*arr_std;
// 	char	*zero_ptr;
// 	// void	*overflow_ptr;

// 	//Basic allocation and zero-initialization check
// 	arr_ft = (int *)ft_calloc(5, sizeof(int));
// 	arr_std = (int *)calloc(5, sizeof(int));
// 	check(1, arr_ft != NULL && ft_memcmp(arr_ft, arr_std, 5 * sizeof(int)) == 0,
// 		"Allocate 5 ints and verify all bytes are 0");
// 	free(arr_ft);
// 	free(arr_std);

// 	//Write and read back from allocated memory
// 	arr_ft = (int *)ft_calloc(3, sizeof(int));
// 	arr_ft[0] = 42;
// 	arr_ft[2] = 1337;
// 	check(2, arr_ft[0] == 42 && arr_ft[1] == 0 && arr_ft[2] == 1337,
// 		"Read/write inside allocated block");
// 	free(arr_ft);

// 	//Zero nmemb (must return a non-NULL pointer that can be freed)
// 	zero_ptr = (char *)ft_calloc(0, 10);
// 	check(3, zero_ptr != NULL, "nmemb = 0 returns freeable pointer");
// 	free(zero_ptr);

// 	//Zero size (must return a non-NULL pointer that can be freed)
// 	zero_ptr = (char *)ft_calloc(10, 0);
// 	check(4, zero_ptr != NULL, "size = 0 returns freeable pointer");
// 	free(zero_ptr);

// 	//Both nmemb = 0 and size = 0
// 	zero_ptr = (char *)ft_calloc(0, 0);
// 	check(5, zero_ptr != NULL, "nmemb = 0 & size = 0 returns freeable pointer");
// 	free(zero_ptr);

// 	// //Multiplication overflow (Francinette / Moulinette crash test)
// 	// overflow_ptr = ft_calloc(SIZE_MAX / 2 + 2, 2);
// 	// check(6, overflow_ptr == NULL,
// 	// 	"size_t multiplication overflow returns NULL");
// 	// free(overflow_ptr);

// 	return (0);
// }
