/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_memcpy.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: jyammine <jyammine@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/10 16:04:17 by jyammine          #+#    #+#             */
/*   Updated: 2026/11/11 13:34:43 by jyammine         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "libft.h"

void	*ft_memcpy(void *dest, void const *src, size_t n)
{
	unsigned char	*c;
	unsigned char	*d;
	size_t				i;

	if (!dest && !src)
		return (0);
	i = 0;
	c = (unsigned char *) dest;
	d = (unsigned char *) src;
	while (i < n)
	{
		c[i] = d[i];
		i++;
	}
	return (dest);
}
