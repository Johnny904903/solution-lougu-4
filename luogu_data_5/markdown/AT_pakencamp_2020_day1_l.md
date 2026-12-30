# AT_pakencamp_2020_day1_l のびたす

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_pakencamp_2020_day1_l

## 题目描述

配点：$500$ 分

筑駒 71 期的数学课上出现了一种名为“のびたす”的运算。$x$ のびたす $y$ 表示将 $x$ 和 $y$ 作为字符串连接起来的操作。

例如，$10$ のびたす $20 = 1020$。对于某个正整数 $x$，对于 $i=1,2,\ldots,Q$，你可以选择以下两种操作之一：

1. 用 $x+A_i$ 替换 $x$；
2. 用 $x$ のびたす $A_i$ 替换 $x$。

操作的方式共有 $2^Q$ 种。请你对于所有可能的操作方式，求出最终得到的 $x$ 的总和，并将结果对 $10^9+7$ 取模。

## 输入格式

输入通过标准输入按以下格式给出。

```
Q x
A_1
A_2
⋮
A_Q
```

## 输出格式

请输出最终所有 $x$ 的总和对 $10^9+7$ 取模的结果。输出末尾请换行。

## 样例

### 样例输入 #1

```text
1 3
10
```

### 样例输出 #1

```text
323
```

### 样例输入 #2

```text
4 10
12
21
30
9
```

### 样例输出 #2

```text
116122282
```

### 样例输入 #3

```text
10 102
2109
10329
710923
49832
5437
57432389
78322
572973938
923483
998244353
```

### 样例输出 #3

```text
986794595
```

## 提示

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_pakencamp_2020_day1_l のびたす

- 作者：analysis（UID 945646）
- 发布时间：2024-12-28 10:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vsp2z4lg

对于拼接操作，假设 $a$ 的长度（十进制下的位数）为 $s$，则相当于 $x \to x \times 10^s+a$。

于是直接跟加法一起维护就好了。

```cpp
#include<bits/stdc++.h>
#define int long long
const int mod=1e9+7;
using namespace std;
int q,x,y,a,b,sz;
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    cin>>q>>x;
    for(int i=1,num=2;i<=q;i++,num=num*2%mod){
        cin>>a;b=a,sz=1,y=0;
        while(b)b/=10,sz=sz*10%mod;
        y=(x+x*sz%mod)%mod;
        y=(y+num*a%mod)%mod;
        x=y;
    }
    cout<<x<<'\n';
    return 0;
}
```

---

### 题解 2：题解：AT_pakencamp_2020_day1_l のびたす

- 作者：腼腆的立辉（UID 1053122）
- 发布时间：2026-04-16 13:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ewf4857f

定义输入的数组为 $a$。

操作 $1$ 可以看做 $x\to x+a_i$，操作 $2$ 可以看做 $x\to x\times10^{\operatorname{len}(a_i)}+a_i$，其中 $\operatorname{len}(t)$ 表示求 $t$ 的长度。

所以最终有 $2^Q$ 种方案。

定义 $f_i$ 是前 $i$ 个数字的方案数总和。

- 对于选择 $1$：

之前的前 $i-1$ 个数字共有 $2^{i-1}$ 种方案，这次选了操作 $1$ 则会有 $2^{i-1}$ 倍的贡献，即  $2^{i-1}\times a_i$。

- 对于选择 $2$：
  
同理之前的前 $i-1$ 个数字共有 $2^{i-1}$ 种方案，这次选了操作 $2$ 则会在原先的 $f_{i-1}$ 上乘上 $10^{\operatorname{len}(a_i)}$，再加上 $2^{i-1}\times a_i$。

---

所以递推式就是：

$$

f_i = \left( (f_{i-1} + 2^{i-1}a_i) + (10^{\operatorname{len}(a_i)}f_{i-1} + 2^{i-1}a_i)
\right) \bmod (10^9 +7)
$$

化简后得：

$$
f_i =\left( (10^{\mathrm{len}(a_i)} + 1) f_{i-1} + 2^i a_i\right)\bmod  (10^9 +7)
$$

最终代码：

```
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e7+10;
const int mod=1e9+7;
int a[N],f,n;
int _pow(int x,int y)//快速幂 
{
	int res=1;
	while(y)
	{
		if(y&1)
		{
			res=res*x%mod;
		}
		x=x*x%mod;
		y>>=1;
	}
	return res;
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin>>n>>f;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
	}
	for(int i=1;i<=n;i++)
	{
		f=(_pow(10,(int)log10(a[i])+1)+1)*f+(1<<i)*a[i];
		f%=mod;
	}
	cout<<f;
	return 0;
}

```

---

### 题解 3：题解：AT_pakencamp_2020_day1_l のびたす

- 作者：dvsfanjo（UID 1198462）
- 发布时间：2024-11-13 17:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/eqt16l6p

# 题解：AT_pakencamp_2020_day1_l のびたす

## 思路

观察递推式，要计算以下两个东西：

$\log_{10} a$ 和 $a^b \bmod (10^9+7)$ 。

对于第一个，直接循环除以 $10$ 直到除不了为止.


```cpp
ll lg10(ll x) {
	ll cnt = -1;
	while (x) {
		x /= 10;
		cnt++;
	}
	return cnt;
}
```

对于第二个，只用快速幂就好了，不会的去[ P1226 ](https://www.luogu.com.cn/problem/P1226) 学。

每次递推需要第二个操作套第一个操作，故总复杂度为 $O(n \log n)$ 。

## code

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const ll mod = 1e9 + 7;
ll n, f, a;
ll lg10(ll x) {
	ll cnt = -1;
	while (x) {
		x /= 10;
		cnt++;
	}
	return cnt;
}
ll qpow(ll a, ll b) {
	ll res = 1;
	while (b) {
		if (b & 1) res = res * a % mod;
		a = a * a % mod;
		b >>= 1;
	}
	return res;
}
int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin >> n >> f;
	for (int i = 1; i <= n; i++) {
		cin >> a;
		f = f * (qpow(10, lg10(a) + 1) + 1) + qpow(2, i) * a;
		f %= mod;
	}
	cout << f << '\n';
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/pakencamp-2020-day1/submissions/59733678)。

看不懂日语，但感觉翻译把题意化简了很多。

---

