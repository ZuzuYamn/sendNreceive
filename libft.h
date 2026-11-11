/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   libft.h                                            :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: jyammine <jyammine@student.42.fr>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/10 15:41:46 by jyammine          #+#    #+#             */
/*   Updated: 2026/11/11 16:11:15 by jyammine         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#ifndef LIBFT_H
# define LIBFT_H

# include <stdio.h>
# include <unistd.h>
# include <stdlib.h>

char			*ft_itoa(int n);
int				ft_isalpha(int c);
int				ft_isdigit(int c);
int				ft_isalnum(int c);
int				ft_isascii(int c);
int				ft_isprint(int c);
int				ft_toupper(int c);
int				ft_tolower(int c);
void			ft_bzero(void *s, int n);
int				ft_strlen(const char *s);
int				ft_atoi(const char *nptr);
char			*ft_strdup(const char *s);
char			*ft_strchr(char *s, int c);
char			*ft_strrchr(char *s, int c);
int				ft_checkin(char const *s, char c);
void			*ft_calloc(size_t n, size_t size);
void			*ft_memset(void *s, int c, size_t n);
int				ft_strncmp(char *s1, char *s2, size_t n);
void			*ft_memchr(const void *s, int c, size_t n);
char			*ft_strjoin(char const *s1, char const *s2);
void			*ft_memcpy(void *dest, void *src, size_t n);
char			*ft_strtrim(char const *s1, char const *set);
void			*ft_memmove(void *dest, void *src, size_t n);
size_t			ft_strlcat(char *dest, char *src, size_t size);
size_t			ft_strlcpy(char *dest, char *src, size_t size);
int				ft_memcmp(const void *s1, const void *s2, size_t n);
char			*ft_substr(char const *s, unsigned int start, size_t len);
char			*ft_strnstr(const char *big, const char *little, size_t len);
#endif