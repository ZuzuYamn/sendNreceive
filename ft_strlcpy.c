/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_strlcpy.c                                       :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: jyammine <jyammine@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/10 17:17:27 by jyammine          #+#    #+#             */
/*   Updated: 2026/11/11 13:35:08 by jyammine         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "libft.h"

size_t	ft_strlcpy(char *dest, char const *src, size_t size)
{
	size_t			i;
	unsigned int	src_len;

	src_len = 0;
	while (src[src_len] != '\0')
		src_len++;
	if (size > 0)
	{
		i = 0;
		while (src[i] != '\0' && i < (size - 1))
		{
			dest[i] = src [i];
			i++;
		}
		dest[i] = '\0';
	}
	return (src_len);
}
//#include <stdio.h>
//int main(void)
//{
//	char c[] = "Hello, 42 beirut";
//	char s[8];
//	printf("%d\n", ft_strlcpy(s,c,8));
//	printf("%s", s);
//	return 0;
//}