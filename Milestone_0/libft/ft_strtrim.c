/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_strtrim.c                                       :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: jyammine <jyammine@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/11 15:33:37 by jyammine          #+#    #+#             */
/*   Updated: 2026/11/13 11:31:56 by jyammine         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "libft.h"

char	*ft_strtrim(char const *s1, char const *set)
{
	int		i;
	int		j;
	int		x;
	char	*ret;

	i = 0;
	j = ft_strlen(s1) - 1;
	x = 0;
	if (!s1 || !set)
		return (NULL);
	while (s1[i] && ft_strchr(set, s1[i]))
		i++;
	while (j >= i && ft_strchr(set, s1[j]))
		j--;
	ret = (char *)malloc(j - i + 2);
	if (!ret)
		return (NULL);
	while (i <= j)
		ret[x++] = s1[i++];
	ret[x] = '\0';
	return (ret);
}

// int main() {
// 	printf("%s", ft_strtrim("eHello kifak mnih?  ", "he "));
// }