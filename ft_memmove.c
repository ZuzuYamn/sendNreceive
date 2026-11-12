/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_memmove.c                                       :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: jyammine <jyammine@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/10 16:45:45 by jyammine          #+#    #+#             */
/*   Updated: 2026/11/11 13:34:49 by jyammine         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "libft.h"

void	*ft_memmove(void *dest, void *src, size_t n)
{
	unsigned char	*c;
	unsigned char	*d;
	size_t				i;

	c = (unsigned char *) dest;
	d = (unsigned char *) src;
	if (!d && !c)
		return (0);
	while (i < n)
	{
		c[i] = d[i];
		i++;
	}
	return (dest);
}
