# AT_agc023_b [AGC023B] Find Symmetries

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc023_b

## 题目描述

Snuke 有两块板子。每块板都是一个 $n$ 行 $n$ 列的网格。对于这两块板子，记第 $i$ 行 $j$ 列的格子为 $(i,j)$。

第一块板子的每个格子上都写着一个小写字母：格子 $(i,j)$ 上的字母为 $S_{i,j}$。第二块板子上没有写任何东西。

Snuke 将以以下方法在第二块板子上写下字母：

首先，选择两个整数 $A$，$B$；然后在第二块板子的每个格子上写下一个字母。具体的说，第二块板子的格子 $(i+A,j+B)$ 将写上 $S_{i,j}$。这里第 $n+k$ 行即第 $k$ 行，第 $n+k$ 列即为第 $k$ 列。

此操作后，若对任意的 $i,j$，第二块板的格子 $(j,i)$ 上的字母和格子 $(i,j)$ 上的字母相同，则称第二块板为“好板”。

请你求出有多少 $A,B$ 满足 $0\le A,B<n$，且经过上述操作后第二块板为“好板”。

## 输入格式

输入来自以下格式的标准输入：

$\boxed{\begin{matrix}n\\
S_{1,1}S_{1,2}\dots S_{1,n}\\
S_{2,1}S_{2,2}\dots S_{2,n}\\
\vdots\\
S_{n,1}S_{n,2}\dots S_{n,n}\end{matrix}}$

## 输出格式

输出一个数，表示有多少 $A,B$ 满足 $0\le A,B<n$，且经过上述操作后第二块板为“好板”。

## 样例

### 样例输入 #1

```text
2
ab
ca
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
4
aaaa
aaaa
aaaa
aaaa
```

### 样例输出 #2

```text
16
```

### 样例输入 #3

```text
5
abcde
fghij
klmno
pqrst
uvwxy
```

### 样例输出 #3

```text
0
```

## 提示

- $1\le n\le 300$。
- $S_{i,j}$ 都是小写字母。

#### 样例解释：

对于样例 1：对于所有可能的 $A$ 和 $B$，二号板上的字母如下所示：

![](https://img.atcoder.jp/agc023/2414e26dc3abb6dd7bfa0c800bb4af0c.png)

当且仅当 $(A,B)=(0,1)$ 或 $(A,B)=(1,0)$ 时满足第二块板是“好板”，因此答案是 $2$。

对于样例 2，所有被选中的 $A$ 和 $B$ 都会使第二块板成为“好板”。

对于样例 3，没有 $A$ 和 $B$ 可以使第二块板成为“好板”。

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：agc023_b

- 作者：myee（UID 105050）
- 发布时间：2023-04-17 16:08
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/1oq8gwko

### 前言

大常数 $O(n^2)$ 跑不过小常数 $O(n^3)$ 实锤了。

### 思路

考虑二维哈希判定矩阵相同。

我们把原矩阵和转置后矩阵均向外延拓至 $2n\times2n$，则每个 $(A,B)$ 对对应的矩阵都是其的一个子矩阵。

同时对两个矩阵上二维哈希就好了。

一个矩阵的二维哈希值为 $\sum_{i=0}^{n-1}\sum_{j=0}^{m-1}v_{i,j}b_1^ib_2^j$，显然可以二维前缀和。

我们先对每个字符做一个到 $[0,998244353)$ 的随机映射，在模 $998244353$ 意义下嗯做就好了。

总复杂度 $O(n^2)$。常数很大。

### Code

使用 `mt19937_64` 的构造函数来进行随机映射。

```cpp
const ullt Mod=998244353,g1=3,g2=114514;
typedef ConstMod::mod_ullt<Mod>modint;
typedef std::vector<modint>modvec;
modint V[605][605],VT[605][605];
modint Pow1[605],Pow2[605];
modint Sum1[605][605],Sum2[605][605];
chr C[305];
int main()
{
#ifdef MYEE
    freopen("QAQ.in","r",stdin);
    freopen("QAQ.out","w",stdout);
#endif
    uint n;scanf("%u",&n);
    for(uint i=0;i<n;i++){
        scanf("%s",C);
        for(uint j=0;j<n;j++)
            VT[j+n][i+n]=VT[j+n][i]=VT[j][i+n]=VT[j][i]=V[i+n][j+n]
                =V[i+n][j]=V[i][j+n]=V[i][j]=std::mt19937_64(C[j])();
    }
    Pow1[0]=1;for(uint i=1;i<=n*2;i++)Pow1[i]=Pow1[i-1]*g1;
    Pow2[0]=1;for(uint i=1;i<=n*2;i++)Pow2[i]=Pow2[i-1]*g2;
    for(uint i=0;i<n*2;i++)for(uint j=0;j<n*2;j++)
        Sum1[i+1][j+1]=V[i][j]*Pow1[i]*Pow2[j],Sum2[i+1][j+1]=VT[i][j]*Pow1[i]*Pow2[j];
    for(uint i=0;i<=n*2;i++)for(uint j=0;j<n*2;j++)
        Sum1[i][j+1]+=Sum1[i][j],Sum2[i][j+1]+=Sum2[i][j];
    for(uint i=0;i<n*2;i++)for(uint j=0;j<=n*2;j++)
        Sum1[i+1][j]+=Sum1[i][j],Sum2[i+1][j]+=Sum2[i][j];
    uint ans=0;
    for(uint a=0;a<n;a++)for(uint b=0;b<n;b++)
        if((Sum1[a+n][b+n]+Sum1[a][b]-Sum1[a][b+n]-Sum1[a+n][b])*Pow1[b]*Pow2[a]
                ==(Sum2[b+n][a+n]+Sum2[b][a]-Sum2[b][a+n]-Sum2[b+n][a])*Pow1[a]*Pow2[b])
            ans++;
    printf("%u\n",ans);
    return 0;
}
```

---

### 题解 2：AT_agc023_b [AGC023B] Find Symmetries 题解

- 作者：Mr_RedStone（UID 766436）
- 发布时间：2025-08-16 16:00
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/iws72m4g

### [题目传送门](https://atcoder.jp/contests/agc023/tasks/agc023_b)

## 思路

考虑对于一组 $(a,b)$ 如何判断能构成“好板”。枚举第一块板子上的每一个 $i,j$，不难发现其在第二块板子上的位置为 $i+a,j+b$，而这个位置要对比的是 $j+b,i+a$，对应回第一个板子就是 $j+b-a,i+a-b$，所以就有了朴素 $O(n^4)$ 暴力，枚举每一对 $(a,b),(i,j)$ 再判断即可。

显然这样无法在时限内通过。考虑优化观察判断的两个位置：$(i,j),(j+b-a,i+a-b)$。发现重复的部分 $b-a,a-b$，他们互为相反数，不难想到对于多组 $(a,b)$，只要他们的差值 $d=b-a$ 相同即可视为相同情况但计数多次，因此考虑优化掉 $O(n^2)$ 枚举 $(a,b)$ 的循环，改为枚举 $d=b-a$，有 $-(n-1)\le d<n$。对于每一个 $d$，显然有 $n-|d|$ 对 $(a,b)$ 满足 $b-a=d$。

需要注意的是，不能从 $0$ 开始枚举 $d$ 到 $n-1$，然后每次计数将答案乘以 $2$ 再特判 $d=0$ 的情况，因为对于 $i,j$，$c_{i,j}=c_{j+b-a,i+a-b}$ 不代表 $c_{i,j}=c_{j-b+a,i-a+b}$。

这里为了方便都没写对 $n$ 取模，写代码时记得对 $n$ 取模。

## 代码

#### [AC记录](https://atcoder.jp/contests/agc023/submissions/68500731)

```cpp
#include<bits/stdc++.h>
using namespace std;
int n;
char c[305][305];
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=0;i<n;i++){
		cin>>c[i];
	}
	int ans=0;
	for(int d=-(n-1);d<n;d++){
		bool flag=1;
		for(int i=0;i<n;i++){
			for(int j=0;j<n;j++){
				if(c[i][j]!=c[(j+d+n)%n][(i-d+n)%n]){
					flag=0;
					break;
				}
			}
		}
		ans+=(n-abs(d))*flag;
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 3：AT3953 [AGC023B] Find Symmetries题解

- 作者：zmza（UID 236414）
- 发布时间：2022-08-02 14:25
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/71654s5m

# 题意简述

给定一个 $n \times n$ 的矩阵 $S$ ，求出有多少个 $0 \leq a,b <n$ ，将最下面 $a$ 行移到最上面，将最右边 $b$ 列移到最左边，满足 $S(i,j)=S(j,i)$ 。

# 解析

首先，我们可以发现，如果 $a,b$ 满足题目要求，那么 $a+x,b+x$ 也一定会满足。为什么呢？因为它们移动的数量一样，所以左下角的正方形移到右上角，最下面的 $x$ 行移到最上面，最右边的列移到最左边。因为 $a,b$ 满足要求，所以左下角的正方形对称，最下面的 $x$ 行和最右边的 $x$ 列对称，所以还是相等的。

所以我们可以枚举 $a$ ，将最下面的 $a$ 行移到最上面，判断是否可行。如果可以，那么计数器就加 $n$ 。因为 $a$ 从 $a$ 到 $n-1$ 再到 $a-1$ ， $b$ 从 $0$ 到 $n-1$ 这 $n$ 种方案都是可行的。

代码：

```cpp
#include <bits/stdc++.h>
using namespace std;
int read()
{
	int sum = 0, ne = 1;
	char ch = getchar();
	for (; (ch < '0' || ch > '9') && ch != '-'; ch = getchar());
	if (ch == '-')
		ne = -1, ch = getchar();
	for (; ch >= '0' && ch <= '9'; ch = getchar())
		sum = (sum << 3) + (sum << 1) + (ch - '0');
	return sum * ne;
}
char mp[305][305], tmp[305][305];
signed main()
{
	int n = read();
	for (int i = 1; i <= n; i++)
		scanf("%s", mp[i] + 1);
	int ans = 0;
	for (int i = 0; i < n; i++)
	{
		for (int j = 1; j <= n; j++)
			for (int k = 1; k <= n; k++)
			{
				if (i + j == n)
					tmp[n][k] = mp[j][k];
				else if (i + j > n)
					tmp[i + j - n][k] = mp[j][k];
				else tmp[i + j][k] = mp[j][k];
			}
		bool flag = 0;
		for (int i = 1; i <= n; i++)
		{
			for (int j = 1; j <= n; j++)
				if (tmp[i][j] != tmp[j][i])
				{
					flag = 1;
					break;
				}
			if (flag)
				break;
		}
		if (!flag)
				ans += n; 
	}
	printf("%d", ans);
	return 0;
}

```

---

### 题解 4：题解：AT_agc023_b [AGC023B] Find Symmetries

- 作者：nick_zha（UID 479716）
- 发布时间：2026-05-08 16:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/o8p01y5l

## 思路

对任意 $x,y$，$T_{x,y} = S_{(x-A)\bmod n,(y-B)\bmod n}$，所以好板条件转为为 $S_{(x-A)\bmod n,(y-B)\bmod n} = S_{(y-A)\bmod n,(x-B)\bmod n}$。

令 $p = x-A,\ q = y-B$（均模 $n$），则 $x = p+A,\ y = q+B$。

右边变为 $S_{(q+B-A)\bmod n,(p+A-B)\bmod n} = S_{(q+d)\bmod n,(p-d)\bmod n}$，其中 $d = B-A \pmod{n}$。于是条件等价于 $\forall p,q \in \{0,1,\dots,n-1\}, S_{p,q} = S_{(q+d)\bmod n,(p-d)\bmod n}$。

易知对于一个 $d$ 有 $n$ 对 $(A,B)$，所以直接枚举 $d$，暴力判断是否为“好板”即可。时间复杂度 $\mathcal{O}(n^3)$，可以通过。

## Code

```cpp
#include <bits/stdc++.h>
using namespace std;
const int M = 305;
char c[M][M];
int main() {
	int n;
	scanf("%d", &n);
	for (int i = 1; i <= n; i++) {
		scanf("%s", c[i] + 1); 
	}
	int ans = 0;
	for (int d = 0; d < n; d++) {
		bool flag = true;
		for (int i = 1; i <= n && flag; i++) {
			for (int j = 1; j <= n; j++) {
				int x = (j + d - 1) % n + 1;
				int y = (i - d - 1 + n) % n + 1;
				if (c[i][j] != c[x][y]) {
					flag = false;
					break;
				}
			}
		}
		if (flag) ans++;
	}
	printf("%d\n", ans * n);  
	return 0;
}
```

---

### 题解 5：AT_agc023_b

- 作者：cosf（UID 516725）
- 发布时间：2024-07-15 15:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n5otgeop

题目要在板一上 $(i + a, j + b) = (j + a, i + b)$。可以发现，$a - b$ 的值相同，则条件相同。

具体的，比如我们令 $a = b + d$，则条件为 $(i + b + d, j + b) = (j + b + d, i + b)$，然后把该条件视为对 $(i + b, j + b)$ 的条件，那么，此时的条件相当于把板一往左上轮换了 $b$ 次之后再根据 $(d, 0)$ 转写到板二的条件。

把板一往左上轮换显然不会影响条件的本质（所有点与对称轴的相对位置不变），因此，在本题中，我们只需要判断形如 $(a, 0)$ 的转写方式有几个满足要求，数出来后乘以 $n$ 即可。

复杂度 $O(n^3)$。

```cpp
#include <iostream>
using namespace std;

#define MAXN 305

string mp[MAXN];

int n;

int main()
{
    cin >> n;
    for (int i = 1; i <= n; i++)
    {
        cin >> mp[i];
        mp[i] = " " + mp[i] + mp[i];
    }
    int res = 0;
    for (int i = 1; i <= n; i++)
    {
        bool e = 0;
        for (int j = 1; j <= n; j++)
        {
            for (int k = 1; k <= n; k++)
            {
                if (mp[j][k + i] != mp[k][j + i])
                {
                    e = 1;
                    break;
                }
            }
            if (e)
            {
                break;
            }
        }
        res += !e;
    }
    cout << res * n << endl;
    return 0;
}

```

---

### 题解 6：题解-AT3953

- 作者：火车司机（UID 51692）
- 发布时间：2020-12-01 16:27
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pp298zv9

## 简要分析

$n^4$ 暴力应该都不难想，$n^2$ 枚举左上角，$n^2$ 判断是否满足要求，但是这样显然会超时

考虑怎么优化

显然 $n^2$ 判断应该是不能再优化的了，因此我们需要减少枚举数量

通过题目的要求我们可以发现，一个正方形满足条件，那么它一定是关于它的主对角线轴对称的

当我们继续以这个正方形的主对角线上的点为左上角时，所形成的新的正方形也一定是满足条件的

因为新的正方形无非就是将原正方形的上方若干行和左边若干列分别顺序不变地移到了最下方和最右边，不影响关于主对角线对称的性质

如果对这一段不懂可以画个图手模一下

有了这个性质我们就只需要枚举 $n$ 条不同的主对角线了，复杂度降为了 $O(n^3)$

## 完整代码

```cpp
#include <bits/stdc++.h>
#define ri register int
#define N 605
using namespace std;
int n, ans;
char s[N][N];
signed main()
{
	scanf("%d", &n);
	for (ri i = 1; i <= n; ++i)
	{
		scanf("%s", s[i] + 1);
		for (ri j = 1; j <= n; ++j)
			s[i][j + n] = s[i][j];
	}
	for (ri i = 1; i <= n; ++i)
		for (ri j = 1; j <= n; ++j)
			s[i + n][j] = s[i + n][j + n] = s[i][j];
	for (ri i = 0; i < n; ++i)
	{
		ri f = 1;
		for (ri x = 2; x <= n && f; ++x)
			for (ri y = 1; y < x && f; ++y)
				if (s[x + i][y] != s[y + i][x])
					f = 0;
		if (f)
			ans += n;
	}
	printf("%d", ans);
	return 0;
}
```

---

