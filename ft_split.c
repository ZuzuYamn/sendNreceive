/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_split.c                                         :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: jyammine <jyammine@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/11 15:56:56 by jyammine          #+#    #+#             */
/*   Updated: 2026/11/11 16:09:34 by jyammine         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "libft.h"

static int  count_str(char const *str, char c)
{
	int    i;
	int    count;

	count = 0;
	i = 0;
	while (str[i] != '\0')
	{
		while (str[i] && str[i] == c)
			i++;
		if (str[i])
			count++;
		while (str[i] && str[i] != c)
			i++;
	}
	return (count);
}

static int  strlen_sep(char const *str, char c)
{
	int    i;

	i = 0;
	while (str[i] && str[i] != c)
		i++;
	return (i);
}

static char *word(char const *str, char c)
{
	int       len;
	int       i;
	char   *word;

	i = 0;
	len = strlen_sep(str, c);
	word = (char *)malloc(sizeof(char) * (len + 1));
	if (!word)
		return (NULL);
	while (i < len)
	{
		word[i] = str[i];
		i++;
	}
	word[i] = '\0';
	return (word);
}

static void free_all(char **strs, int i)
{
	while (i-- > 0)
		free(strs[i]);
	free(strs);
}

char    **ft_split(char const *str, char c)
{
	char   **strs;
	int       i;

	i = 0;
	strs = (char **)malloc(sizeof(char *) * (count_str(str, c) + 1));
	if (!strs)
		return (NULL);
	while (*str)
	{
		while (*str && *str == c)
			str++;
		if (*str)
		{
			strs[i] = word(str, c);
			if (!strs[i])
			{
				free_all(strs, i);
				return (NULL);
			}
			i++;
		}
		while (*str && *str != c)
			str++;
	}
	strs[i] = 0;
	return (strs);
}

// int main(void)
// {
// 	int i= 0;
// 	char **split = ft_split("  Hello   kifik mniha?", '\0');
// 	while (split[i]){
// 		printf("%s", split[i]);
// 		i++;
// 	}
// }