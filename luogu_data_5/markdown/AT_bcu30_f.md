# AT_bcu30_f 数列と計算

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_bcu30_f

## 题目描述

在某个小镇上，住着一只喜欢数列的黑猫和一只喜欢计算的狼。今天，他们决定一起用某个数列进行计算游戏。

黑猫拥有一个长度为 $N$ 的整数序列 $\{a_i\}$，他会在这个数列相邻的项之间插入 $+$ 或 $×$，组成一个表达式。然后，狼会计算这些表达式的值。两人想用这个整数序列尽可能长时间地玩下去，于是他们决定，把所有可以组成的表达式（总共有 $2^{N-1}$ 种）都列出来，并计算所有表达式值的总和。

为了最终检查答案是否正确，他们想把这个总和对 $1,000,000,007\ (=\ 10^9+7)$ 取模。于是，两人请求你——在编程竞赛中不断磨练自己的你——编写程序帮他们完成这个计算。

需要注意的是，$×$ 的运算优先级高于 $+$。

## 输入格式

输入按以下形式给出：

> $N$ $a_1$ $a_2$ … $a_N$

## 输出格式

输出所求的答案。

## 样例

### 样例输入 #1

```text
3
1 2 3
```

### 样例输出 #1

```text
24
```

### 样例输入 #2

```text
2
28055 35642
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
12
31415926 535897932 38462643 383279502 884197 169399375 105820974 944592307 81640628 620899862 803482534 21170679
```

### 样例输出 #3

```text
626713706
```

## 提示

### 约束条件

- $1\leq N\leq 10^5$
- $1\leq a_i\leq 10^9$ $(1\leq i\leq N)$
- $a_i$ 是整数。

### 样例解释 1

所有可能的表达式为，$1+2+3$，$1+2×3$，$1×2+3$，$1×2×3$ 共 $4$ 种。计算这些式子，答案分别为 $6$、$7$、$5$、$6$，所以总和为 $6+7+5+6=24$。

### 样例解释 2

所求总和为 $1000000007\ (=10^9+7)$，因此对 $10^9+7$ 取模后输出 $0$。

由 ChatGPT 5 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：数列と計算

- 作者：Hisaishi_Kanade（UID 575994）
- 发布时间：2023-03-30 18:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1xy6dagz

不难想到，以加号为划分，设 $S_{i}$ 表示前 $i$ 个个数的结果之和。

+ $S_{i}=\left(\prod\limits_{k=1}^{i} a_i\right)+\sum\limits_{k=1}^{i-1}\left(S_k+2^{k-1}\times{}\prod\limits_{p=k+1}^{i} a_{p}\right)$

$k$ 就是枚举最后一个加号的断点位置，$\prod\limits_{p=k+1}^{i} a_{p}$ 是分割后后半段的贡献，乘 $2^{k-1}$ 是因为 $S_{k}$ 中有这么多种情况。

这个式子 $O(n^2)$，所以得推一推。

+ 原式 $\to$ $\left(\prod\limits_{k=1}^{i} a_i\right)+\sum\limits_{k=1}^{i-1}S_k+\sum\limits_{k=1}^{i-1}\left(2^{k-1}\times{}\prod\limits_{p=k+1}^{i} a_{p}\right)$

发现：

1. $\prod\limits_{k=1}^{i} a_i$ 可以前缀和求出。
2. $\sum\limits_{k=1}^{i-1}S_k$ 同理可以前缀和求出。
3. $\sum\limits_{k=1}^{i-1}\left(2^{k-1}\times{}\prod\limits_{p=k+1}^{i} a_{p}\right)$ 可以在第一条的基础上再套一个前缀和求出。

这样，三层前缀和糊脸上，大概可以 $O(n)$ 求出 $S_n$。

但是你有没有发现求 $2^{k-1}$ 用快速幂，这个东西就 $O(n\log n)$ 了，所以预处理 $2^n$ 保证复杂度为 $O(n)$。

```cpp
#include <stdio.h>
const int p=1e9+7;
int n,i;
int a[100005],sum[100005];
long long f[100005],pre[100005],prod[100005],pw[100005];
int main()
{
	pw[0]=1;
	scanf("%d",&n);
	for(i=1;i<=n;++i)
	{
		scanf("%d",a+i);
		pw[i]=(pw[i-1]<<1)%p;
	}
	f[1]=sum[1]=prod[1]=a[1]%p;
	for(i=2;i<=n;++i)
	{
		prod[i]=prod[i-1]*a[i]%p;
		pre[i]=(pre[i-1]*a[i]%p+a[i]*pw[i-2]%p)%p;
		f[i]=(sum[i-1]+pre[i]+prod[i])%p;
		sum[i]=(sum[i-1]+f[i])%p;
	}
	printf("%lld\n",f[n]);
	return 0;
}


```

---

### 题解 2：题解 AT2326 【数列と計算】

- 作者：Shawk（UID 106024）
- 发布时间：2020-07-09 21:10
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ldzz1em4

* 一个式子里既有加号又有乘号，不好处理，可以想最后一个加号的位置，有$n-1$种情况：

* 定义`f[i]`为前i个数据题意求出的和，有：

$f_i \doteq \sum_{j=1}^{i-1}(f_j+\prod_{k=j+1}^{i}a_k\times 2^{j-1})+\prod_{k=1}^{i}a_k$

* 将第一项拆开，得到

$f_i \doteq \sum_{j=1}^{i-1}f_j+\sum_{j=1}^{i-1}(\prod_{k=j+1}^{i}a_k\times 2^{j-1})+\prod_{k=1}^{i}a_k$

* 然后就根据这个式子求就可以了

`f[i] = s[i-1] + sp[i] + p[i];//一一对应`

* 代码
```cpp
#include <cstdio>
#define int long long
using namespace std;
const int N = 1e5+5, M = 1e9+7;
int n, a[N], f[N], s[N], sp[N], p[N];
int qpow(int a, int x) {
        int ans = 1;
        while (x) {
                if (x & 1) ans = ans * a % M;
                a = a * a % M;
                x >>= 1;
        }
        return ans;
}
signed main() {
        scanf("%lld", &n);
        for (int i = 1; i <= n; ++i)
                scanf("%lld", &a[i]);
        f[1] = s[1] = p[1] = a[1] % M;
        for (int i = 2; i <= n; ++i) {
                sp[i] = (sp[i-1] * a[i] % M + a[i] * qpow(2, i-2) % M) % M;
                p[i] = p[i-1] * a[i] % M;
                f[i] = (s[i-1] + sp[i] + p[i]) % M;
                s[i] = (s[i-1] + f[i]) % M;
        }
        printf("%lld\n", f[n]);
        return 0;
}

```

---

### 题解 3：题解：AT_bcu30_f 数列と計算

- 作者：_Cheems（UID 514283）
- 发布时间：2024-10-18 11:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jzw484m8

来篇小清新的题解。

考虑让每个极大连续乘积段（即全用 * 连接的）的贡献挂在它最后一个元素上，记 $f_i$ 表示以 $i$ 为结尾的乘积段在所有情况下的价值之和，那么答案就是 $\sum 2^{\max(0,n-i-1)}f_i$。

$f$ 的转移是容易的：$f_i\gets a_if_{i-1}+a_i2^{\max(0,i-2)}$。即分讨 $a_i$ 前面是 * 还是 +。

复杂度 $O(n)$。

#### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;

#define int long long
const int N = 1e5 + 5, mod = 1e9 + 7;
int n, a, f[N], pw[N], ans;

signed main(){
	pw[0] = 1;
	for(int i = 1; i < N; ++i) pw[i] = pw[i - 1] * 2ll % mod;
	cin >> n;
	for(int i = 1; i <= n; ++i){
		scanf("%lld", &a);
		f[i] = (f[i - 1] * a % mod + pw[max(0ll, i - 2)] * a % mod) % mod;
		ans = (ans + f[i] * pw[max(0ll, n - i - 1)] % mod) % mod;
	}
	cout << ans;
	return 0;
}

```

---

### 题解 4：题解 AT2326 【数列と計算】

- 作者：dead_X（UID 111055）
- 发布时间：2021-01-05 20:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0rngg4w6

## 思路
我们考虑套路把答案拆成**每个数贡献**的和，再将**总和**拆为**总数乘期望**的形式。。

一开始我想拆的是 $a_i$ 对答案的总贡献，但是发现这样形如 $a_3\times a_4\times a_5$ 的式子会被算很多遍。对于这个问题，我并没有什么好方法。

因此，我换了个思路：我们计算 $a_i$ 是乘法最后一个数的贡献。

这样我们就豁然开朗了。假设前 $i$ 个数的平均贡献为 $f_i$，第 $i+1$ 个数的贡献就为 $\frac{1}{2}(f_i+1)a_{i+1}$，原因是前一个符号有 $\frac{1}{2}$ 的概率取乘，$\frac{1}{2}$ 的概率取加，而加号前的贡献我们已经算过了。

最后，我们把平均贡献乘上 $2^{n-2}$ 之后求和就是最终答案了，因为我们只固定了第 $i$ 位后面的符号，而其余 $n-2$ 个符号可以随便取，因此方案数是 $2^{n-2}$。特别地，最后一位后面没有符号，因此要乘 $2^{n-1}$。

注意 $n=1$ 特判。
## 代码
```
#include<bits/stdc++.h>
#define int long long
using namespace std;
inline int read()
{
    int x=0;char ch=getchar();
    while(ch<'0'||ch>'9') ch=getchar();
    while(ch>='0'&&ch<='9')x=x*10+(ch&15),ch=getchar();
    return x;
}
const int p=1000000007,inv2=500000004;
int qp(int x,int y)
{
    int res=1;
    for(int now=x; y; now=now*now%p,y>>=1) (y&1)&&(res=res*now%p);
    return res;
}
int a[100003],pre[100003];
signed main()
{
    int n=read();
    if(n==1) printf("%lld\n",read()),exit(0);
    int t=qp(2,n-2),ans=0;
    for(int i=1; i<=n; ++i) a[i]=read();
    pre[0]=1;
    for(int i=1; i<=n; ++i) pre[i]=a[i]*(pre[i-1]+1)%p*inv2%p,ans=(ans+pre[i])%p;
    ans=(ans+pre[n])%p;
    printf("%lld\n",ans*t%p);
    return 0;
}
```

---

