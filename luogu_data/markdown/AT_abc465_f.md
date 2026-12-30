# AT_abc465_f [ABC465F] Sjeltzer?

- 难度：提高+/省选−（difficulty=4）
- 标签：前缀和, 容斥原理
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc465_f

## 题目描述

某台冰箱为每种饮料分配一个 $6$ 位数字字符串作为其编号。

该冰箱中共存放了 $N$ 种饮料。第 $i$ 种饮料的编号为 $S_i$，体积为 $V_i$。$S_1, \dots, S_N$ 互不相同。

你需要回答 $Q$ 个询问。每个询问以两个 $6$ 位数字字符串 $x, y$ 给出，具体要求如下：

- 在冰箱存放的饮料中，找到所有编号 $s$ 满足下述对每个 $k=1,\dots,6$ 成立的条件的饮料，求它们体积之和：
    - $x_k \leq s_k \leq y_k$ ，其中 $s_k, x_k, y_k$ 表示 $s,x,y$ 的第 $k$ 位的数字。

## 输入格式

输入按以下格式从标准输入读入：

> $N$  $S_1$  $V_1$  $\dots$  $S_N$  $V_N$  $Q$  $\mathrm{query}_1$  $\vdots$  $\mathrm{query}_Q$

这里，$\mathrm{query}_q$ 为第 $q$ 个询问，格式如下：

> $x$  $y$

## 输出格式

输出共 $Q$ 行，每行输出第 $q$ 个询问的答案。

## 样例

### 样例输入 #1

```text
5
000000 1
314159 2
161803 10
169231 5
384400 20
4
150001 269944
302010 396939
000000 999999
999000 000444
```

### 样例输出 #1

```text
15
0
38
0
```

### 样例输入 #2

```text
8
778722 12744734
488742 359266786
955942 335004463
454854 331175626
934246 179761526
927777 657312747
652568 109900930
753279 405123850
8
201000 785589
202325 955898
310401 875947
044023 988999
111230 567897
133241 577989
101033 999499
453013 796988
```

### 样例输出 #2

```text
515024780
109900930
0
331175626
331175626
331175626
584885376
331175626
```

## 提示

### 样例解释 1

对于第一个询问，满足条件的为第 3 个和第 4 个饮料。

对于第二个询问，没有饮料满足条件。

对于第三个询问，满足条件的为第 1、2、3、4、5 个饮料。

对于第四个询问，没有饮料满足条件。

### 数据范围

- $N$ 是一个整数。
- $1 \leq N \leq 3 \times 10^5$
- $S_i$ 为仅包含数字（`0`-`9`）的字符串。
- $|S_i|=6$
- $S_1, \dots, S_N$ 互不相同。
- $V_i$ 是一个整数。
- $1 \leq V_i \leq 10^9$
- $Q$ 是一个整数。
- $1 \leq Q \leq 3 \times 10^5$
- 每个询问中，$x$ 和 $y$ 都是仅包含数字（`0`-`9`）的字符串。
- 每个询问中，$|x|=|y|=6$。

由 ChatGPT 5 翻译

## 题解（共 18 篇，已抓取 18 篇）

### 题解 1：题解：AT_abc465_f [ABC465F] Sjeltzer?

- 作者：小屹0_0（UID 1387277）
- 发布时间：2026-07-10 20:04
- 点赞：16
- 原文链接：https://www.luogu.com.cn/article/4eh8uqdt

## 前言

阅读本题解前，你需要知道：

1. 高维前缀和
2. 容斥

:::info[戳这里了解高维前缀和]
回忆一维前缀和：

```cpp
for (int i = 1; i <= n; i ++ ) pre[i] = pre[i - 1] + val[i];
```

回忆二维前缀和：

```cpp
for (int i = 1; i <= n; i ++ )
  for (int j = 1; j <= n; j ++ )
    pre[i][j] = pre[i - 1][j] + pre[i][j - 1] - pre[i - 1][j - 1] + val[i][j];
```

然而二维前缀和有另一种写法：

```cpp
for (int i = 1; i <= n; i ++ )
  for (int j = 1; j <= n; j ++ )
    pre[i][j] = val[i][j];
for (int i = 1; i <= n; i ++ )
  for (int j = 1; j <= n; j ++ )
    pre[i][j] += pre[i - 1][j];
for (int i = 1; i <= n; i ++ )
  for (int j = 1; j <= n; j ++ )
    pre[i][j] += pre[i][j - 1];
```

原理就是，第一次我们将 $pre_{i, j}$ 直接设为我们当前点的价值。

第二次我们将 $pre_{i, j}$ 设为 $\sum\limits_{k = 1}^{i} val_{k, j}$，即对列作前缀和。

第三次我们将 $pre_{i, j}$ 设为 $\sum\limits_{x = 1}^{i} \sum\limits_{y = 1}^{j} val_{x, y}$，即二维前缀和。

为什么这样算出来的就是二维前缀和呢？其实是因为，我们将这一行所有 $\leq j$ 的列前缀和求和，就是所有 $x \leq i$，$y \leq j$ 的 $val_{x, y}$ 之和。

于是我们考虑推广这个做法，对于三位前缀和，我们这么做：

```cpp
for (int i = 1; i <= n; i ++ )
  for (int j = 1; j <= n; j ++ )
    for (int k = 1; k <= n; k ++ )
      pre[i][j][k] = val[i][j][k];
for (int i = 1; i <= n; i ++ )
  for (int j = 1; j <= n; j ++ )
    for (int k = 1; k <= n; k ++ )
      pre[i][j][k] += pre[i - 1][j][k];
for (int i = 1; i <= n; i ++ )
  for (int j = 1; j <= n; j ++ )
    for (int k = 1; k <= n; k ++ )
      pre[i][j][k] += pre[i][j - 1][k];
for (int i = 1; i <= n; i ++ )
  for (int j = 1; j <= n; j ++ )
    for (int k = 1; k <= n; k ++ )
      pre[i][j][k] += pre[i][j][k - 1];
```

依此类推。

注意：我们有时为了简化代码，将高维前缀和表现为一维（比如我的代码）但是实质还是高维前缀和。
:::

我们认为读者已经掌握容斥。

## 思路

首先，我们处理出 $c_{a, b, c, d, e, f}$ 表示，第一位数码 $\leq a$，第二位数码 $\leq b$，第三位数码 $\leq c$，……的数字的价值之和。

这一部分可以使用高维前缀和完成。

然后我们考虑每一位都满足一个处于 $x_i \sim y_i$ 之间的限制这个怎么做。

将限制拆成 $\leq y_i$ 减 $\leq x_i - 1$。

考虑容斥，枚举 $\text{mask} < 2^6$，$\text{mask}$ 的第 $i$ 位为 $0$ 表示遵守了 $\leq y_i$ 这个限制，否则表示 $\leq x_i - 1$，然后根据容斥系数（$\text{mask}$ 二进制中 $1$ 的数量的奇偶决定的 $1$ 或 $-1$）计算即可。

具体的，假设根据上一步得出的六位的限制分别是 $\leq i_1$，$\leq i_2$，……同时设 $\text{mask}$ 的二进制 $1$ 的数量为 $x$。

此时，答案加上 $c_{i_1, i_2, i_3, i_4, i_5, i_6} \times (-1)^{x}$。

## 实现

我的实现中：

- $f_i$ 的 $i$ 为一个 $< 10^6$ 的数字，其实就是将 $a \sim f$ 压缩了。
- 注意这个 $x_i - 1 < 0$ 的情况，此时直接跳过该 $\text{mask}$ 即可。
- 注意数组大小。

:::success[code & [submission](https://atcoder.jp/contests/abc465/submissions/77201463)]
```cpp
#include <bits/stdc++.h>
using namespace std;

#define ll long long
#define int long long
#define pii pair<int, int>
#define pll pair<ll, ll>
#define fi first
#define se second
bool begin_mem;
const int N = 3e5 + 5, M = 1e6 + 5;
const int inf = 1e9, mod = 998244353;
const ll INF = 1e18;

int n, a[N], pre[M];
string s;

void init(){
}
void solve(){
	cin >> n;
	for (int i = 1; i <= n; i ++ ){
		string s; cin >>s;
		a[i] = 0;
		for (auto c : s) a[i] = 10 * a[i] + c - '0';
//		if (i == 2){
//			cout << a[i] << "\n";
//			return ;
//		}
		
		int v; cin >>v;
		pre[a[i]] += v;
//		if (i == 2) return ;
	}
	
//	return ;
	
	for (int j = 1; j < 1000000; j *= 10)
		for (int i = 1; i < 1000000; i ++ )
			if ((i / j) % 10 > 0)
				pre[i] += pre[i - j];
	
	int q; cin >> q;
	while (q -- ){
		string ls, rs; cin >> ls >> rs;
		
		bool flag = true;
		for (int i = 0; i < 6; i ++ ) if (ls[i] > rs[i]) flag = false;
		if (!flag){
			cout << "0\n";
			continue;
		}
		
//		int l = 0, r = 0;
//		for (auto c : ls) l = 10 * l + c - '0';
//		for (auto c : rs) r = 10 * r + c - '0';
		
		int res = 0;
		for (int i = 0; i < (1 << 6); i ++ ){
			int x = 0;
			
			flag = true;
			for (int j = 0; j < 6; j ++ ){
				int c = 0;
				if ((i >> j) & 1) c = ls[j] - '0' - 1;
				else c = rs[j] - '0';
				if (c < 0) flag = false;
				if (flag) x = x * 10 + c;
			}
			
			if (flag){
				if (__builtin_popcount(i) & 1) res -= pre[x];
				else res += pre[x];
			}
		}
		
		cout << res << "\n";
	}
}

bool end_mem;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);

	int T = 1;
//	cin >> T;
	while (T -- ) init(), solve();

	cerr << "Memory AwA " << fixed << setprecision(13) << abs(&begin_mem - &end_mem) / 1024.0 / 1024.0 << " Mb.\n";
	cerr << "Memory AwA " << fixed << setprecision(13) << abs(&begin_mem - &end_mem) / 1024.0 / 1024.0 / 1024.0 << " Gb.\n";
}

/*



*/
```
:::

---

### 题解 2：AT_abc465_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-07-06 10:05
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/w9o5lrom

六维前缀和板子。

除了代码写出来很丑以外还是很简单的 hhh。

---

你看这个题目到底让我们干什么，说白了就是把这些编号按数码拆成 $6$ 位，然后放到一个六维空间里去求一个块的和。说白了就是六维前缀和喵。

然后你去做六维前缀和就行了，维护是简单的，从六个维度分别累加即可。但是，我们要求一个部分的和，这个怎么算呀？

当然是容斥啦！考察一维和二维的公式 $s_j - s_{i-1}$ 以及 $s_{x_2,y_2} - s_{x_2,y_1 - 1} - s_{x_1 - 1,y_2} + s_{x_1 - 1,y_1 - 1}$，发现每个维度都有 $A - 1$ 或 $B$ 两种选择（假设区间是 $[A,B]$），这是 $2^k$ 的，在本题中 $k=6$ 可以接受。至于正负号，只要其中含有的 $B$ 数量与 $k$ 同奇偶就是正号，否则就是负号啦 qwq。

然后就做完了，你这个维护一下就行，注意题目的数码范围是 $0~9$ 需要偏移一下（否则数组会有 $-1$ 下标越界）。

实现注意一下细节就行喵。

::::success[code && [submission](https://atcoder.jp/contests/abc465/submissions/77200395)]
```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
#define _i128 __int128
using namespace std;
const int N = 12;
LL n,s[N][N][N][N][N][N],Q;
int dx[]={0,0,0,0,0,0};
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
void solll(){
    for(int x1=1;x1<=10;x1++)
      for(int x2=1;x2<=10;x2++)
        for(int x3=1;x3<=10;x3++)
          for(int x4=1;x4<=10;x4++)
            for(int x5=1;x5<=10;x5++)
              for(int x6=1;x6<=10;x6++)
                s[x1][x2][x3][x4][x5][x6]+=s[x1-dx[0]][x2-dx[1]][x3-dx[2]][x4-dx[3]][x5-dx[4]][x6-dx[5]];
}
int main(){
    n=read();
    for(int i=1;i<=n;i++){
        string str;cin>>str;
        LL val=read();
        s[str[0]-'0'+1][str[1]-'0'+1][str[2]-'0'+1][str[3]-'0'+1][str[4]-'0'+1][str[5]-'0'+1]=val;
    }
    for(int i=0;i<6;i++){
        if(i)dx[i-1]=0;
        dx[i]=1;solll();
    }
    Q=read();
    while(Q--){
        string x,y;cin>>x>>y;
        LL ans=0;bool flag=0;
        for(int i=0;i<6;i++)
            if(x[i]>y[i])flag=1;
        if(flag){cout<<"0\n";continue;}
        for(int st=0;st<(1<<6);st++){
            string str;str=x;
            LL pc=0;
            for(int i=0;i<6;i++)
                if((st>>i)&1)str[i]=y[i]+1,pc++;
            if(pc%2==0)pc=1;else pc=-1;
            ans+=pc*s[str[0]-'0'][str[1]-'0'][str[2]-'0'][str[3]-'0'][str[4]-'0'][str[5]-'0'];
        }
        cout<<ans<<"\n";
    }
    return 0;
}
```
::::

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 3：题解：AT_abc465_f [ABC465F] Sjeltzer?

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-07-07 14:16
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/3z2oa90a

我在 abc465 开始后的第 120 分钟左右通过了这道题，但不知道为什么排行榜上没有算我过了，可能是 atcoder 坏掉了吧。

---

高维前缀和板子题。

做一个 $6$ 维的前缀和，$f_{i,j,k,l,m,o}$ 表示各个数位上的数字均小于 $\overline{ijklmo}$ 相应数位上的数字的总价值和。

预处理前缀和时，可以依次对每一维上做一个前缀和，这样可以避免容斥的 $O(2^k10^k)$，将时间复杂度降为 $k10^k$。其中 $k$ 为位数，即 $6$。

每次询问的时候 $2^k$ 大力容斥即可。注意特判 $0$ 和前比后大的情况。时间复杂度 $O(N+k10^k+2^kQ)$，$k$ 为编号位数。

:::success[AC code]

```
#include<bits/stdc++.h>
#define int long long
using namespace std;
int read()
{
	int x;
	cin>>x;
	return x;
}
void writen(int x)
{
	cout<<x<<endl;
}
const int N=12;
int n,q,f[N][N][N][N][N][N];
signed main()
{
	n=read();
	for(int i=1,s,v;i<=n;i++)
	{
		s=read(),v=read(),
		f[s/100000][s/10000%10][s/1000%10][s/100%10][s/10%10][s%10]+=v;
	}
	for(int i=1;i<=9;i++)for(int j=0;j<=9;j++)for(int k=0;k<=9;k++)
		for(int l=0;l<=9;l++)for(int m=0;m<=9;m++)for(int o=0;o<=9;o++)
			f[i][j][k][l][m][o]+=f[i-1][j][k][l][m][o];
	for(int i=0;i<=9;i++)for(int j=1;j<=9;j++)for(int k=0;k<=9;k++)
		for(int l=0;l<=9;l++)for(int m=0;m<=9;m++)for(int o=0;o<=9;o++)
			f[i][j][k][l][m][o]+=f[i][j-1][k][l][m][o];
	for(int i=0;i<=9;i++)for(int j=0;j<=9;j++)for(int k=1;k<=9;k++)
		for(int l=0;l<=9;l++)for(int m=0;m<=9;m++)for(int o=0;o<=9;o++)
			f[i][j][k][l][m][o]+=f[i][j][k-1][l][m][o];
	for(int i=0;i<=9;i++)for(int j=0;j<=9;j++)for(int k=0;k<=9;k++)
		for(int l=1;l<=9;l++)for(int m=0;m<=9;m++)for(int o=0;o<=9;o++)
			f[i][j][k][l][m][o]+=f[i][j][k][l-1][m][o];
	for(int i=0;i<=9;i++)for(int j=0;j<=9;j++)for(int k=0;k<=9;k++)
		for(int l=0;l<=9;l++)for(int m=1;m<=9;m++)for(int o=0;o<=9;o++)
			f[i][j][k][l][m][o]+=f[i][j][k][l][m-1][o];
	for(int i=0;i<=9;i++)for(int j=0;j<=9;j++)for(int k=0;k<=9;k++)
		for(int l=0;l<=9;l++)for(int m=0;m<=9;m++)for(int o=1;o<=9;o++)
			f[i][j][k][l][m][o]+=f[i][j][k][l][m][o-1];
	q=read();
	for(int p=1,x,y,i[2],j[2],k[2],l[2],m[2],o[2],ans,sum;p<=q;p++)
	{
		x=read(),y=read(),ans=0,
		i[0]=x/100000,j[0]=x/10000%10,k[0]=x/1000%10,l[0]=x/100%10,
		m[0]=x/10%10,o[0]=x%10,i[1]=y/100000,j[1]=y/10000%10,
		k[1]=y/1000%10,l[1]=y/100%10,m[1]=y/10%10,o[1]=y%10,
		i[0]--,j[0]--,k[0]--,l[0]--,m[0]--,o[0]--;
		for(int i1=0;i1<=1;i1++)if(i[i1]>=0)
		for(int i2=0;i2<=1;i2++)if(j[i2]>=0)
		for(int i3=0;i3<=1;i3++)if(k[i3]>=0)
		for(int i4=0;i4<=1;i4++)if(l[i4]>=0)
		for(int i5=0;i5<=1;i5++)if(m[i5]>=0)
		for(int i6=0;i6<=1;i6++)if(o[i6]>=0)
		{
			sum=0;
			if(i1==1)sum=-~sum;
			if(i2==1)sum=-~sum;
			if(i3==1)sum=-~sum;
			if(i4==1)sum=-~sum;
			if(i5==1)sum=-~sum;
			if(i6==1)sum=-~sum;
			ans+=(sum&1?-1:1)*f[i[i1]][j[i2]][k[i3]][l[i4]][m[i5]][o[i6]];
		}
		if(i[0]>i[1])ans=0;
		if(j[0]>j[1])ans=0;
		if(k[0]>k[1])ans=0;
		if(l[0]>l[1])ans=0;
		if(m[0]>m[1])ans=0;
		if(o[0]>o[1])ans=0;
		writen(ans);
	}
	return 0;
}
```

:::

---

### 题解 4：题解：AT_abc465_f [ABC465F] Sjeltzer?

- 作者：manboo（UID 1276888）
- 发布时间：2026-07-07 10:14
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/jpvj6is9

我看好多大佬用高维前缀和写，那本蒟蒻就讲讲如何只用最简单的容斥原理过掉这道题。

一个六位数字 ID 可以拆分出六个数，因此可以将其视为在六维空间中的点。不过这太难了，我们先从二维平面说起。

对于一个两位数字 ID，将其拆分出十位数和个位数，作为横纵坐标，从而将其视为二维平面的点，点权为 ID 对应的价值。那么，询问两个两位数字 ID 边界，就是在平面上对矩形求价值和。利用二维前缀和，设 $f_{i, j}$ 表示从 $(0, 0)$ 到 $(i, j)$ 之和，枚举横纵坐标 $i, j$，则有递推式：$f_{i, j} = a_{i, j} + f_{i - 1, j} + f_{i, j - 1} - f_{i - 1, j - 1}$，其中 $a_{i,j}$ 表示点 $(i,j)$ 上的价值之和。对于询问 $(i_l, j_l), (i_r, j_r)$，利用二维容斥，答案即为：$f_{i_r, j_r} - f_{i_l - 1, j_r} - f_{i_r, j_l - 1} + f_{i_l - 1, j_l - 1}$。

那么扩展到六维，就可以利用六维前缀和与六维容斥，设 $f_{i, j, k, x, y, z}$ 表示从 $(0, 0, 0, 0, 0, 0)$ 到 $(i, j, k, x, y, z)$ 之和，我们仿照二维前缀和，枚举六个坐标 $i, j, k, x, y, z$，然后枚举 $S = 1 \sim 2 ^ 6$，令 $S$ 二进制下为 $1$ 的位置，转移坐标为原坐标减一；为 $0$ 的位置，转移坐标为原坐标，得到转移坐标 $ni, nj, nk, nx, ny, nz$，则有递推式：$f_{i, j, k, x, y, z} = a_{i, j, k, x, y, z} +\sum\limits_{S = 1} ^ {2 ^ 6} (-1)^{|S| - 1} f_{ni, nj, nk, nx, ny, nz}$，其中 $|S|$ 表示 $S$ 在二进制下 $1$ 的个数。

对于询问 $(i_l, j_l, k_l, x_l, y_l, z_l), (i_r, j_r, k_r, x_r, y_r, z_r)$，我们仿照二维容斥，枚举 $S = 0 \sim 2 ^ 6$，令 $S$ 二进制下为 $1$ 的位置，转移坐标为 $l$ 坐标减一；为 $0$ 的位置，转移坐标为 $r$ 坐标，得到转移坐标 $i, j, k, x, y, z$，答案即为：$\sum\limits_{S = 0} ^ {2 ^ 6} (-1)^{|S|} f_{i, j, k, x, y, z}$，其中 $|S|$ 表示 $S$ 在二进制下 $1$ 的个数。

为什么求前缀和时，$S$ 从 $1$ 开始呢？因为当 $S=0$ 时，转移坐标全部为原坐标，但 $f_{ni, nj, nk, nx, ny, nz}$ 是没有值的，用不着。求容斥时，当 $S = 0$ 时，转移坐标全部为 $r$ 坐标，这显然是需要算上的。

为了防止 $0$ 减一得到 $-1$ 这种越界情况，我统一将坐标增加了一。需要注意的是，询问可能不合法，需要特判一下（还好样例里有）。时间复杂度 $O(n \cdot k + k \cdot 10 ^ k \cdot 2 ^ k + q \cdot k \cdot 2 ^ k)$，其中 $k = 6$，这一块基本稳定在 $2\times 10 ^ 7$。

那么我们清新优美的容斥代码就敲好了：

```c++
const int N = 300005;
int n, maxS;
ll a[11][11][11][11][11][11], f[11][11][11][11][11][11];
int num[6], l[6], r[6], cnt[64], pw[6];
char s[6];
signed main(){
	n = read(), maxS = (1 << 6);
	for(int i = 1, j; i <= n; i++){
		for(scanf("%s", s), j = 0; j < 6; j++) num[j] = (s[j] ^ 48) + 1;
		int x = read();
		a[num[0]][num[1]][num[2]][num[3]][num[4]][num[5]] += x;
	}
	for(int S = 0; S < maxS; S++) cnt[S] = __builtin_popcountll(S) & 1;
	for(int i = 0; i < 6; i++) pw[i] = (1 << i);
	for(int i = 1; i <= 10; i++)
		for(int j = 1; j <= 10; j++)
			for(int k = 1; k <= 10; k++)
				for(int x = 1; x <= 10; x++)
					for(int y = 1; y <= 10; y++)
						for(int z = 1; z <= 10; z++){
							f[i][j][k][x][y][z] = a[i][j][k][x][y][z];
							for(int S = 1; S < maxS; S++){
								int ni = i, nj = j, nk = k, nx = x, ny = y, nz = z;
								if(S & pw[0]) ni--;
                                if(S & pw[1]) nj--;
                                if(S & pw[2]) nk--;
                                if(S & pw[3]) nx--;
                                if(S & pw[4]) ny--;
                                if(S & pw[5]) nz--;
                                ll now = f[ni][nj][nk][nx][ny][nz];
								if(cnt[S]) f[i][j][k][x][y][z] += now;
								else f[i][j][k][x][y][z] -= now;
							}
						}
	for(int q = read(), j; q; q--){
		for(scanf("%s", s), j = 0; j < 6; j++) l[j] = (s[j] ^ 48);
		for(scanf("%s", s), j = 0; j < 6; j++) r[j] = (s[j] ^ 48) + 1;
		for(j = 0; j < 6; j++)
			if(l[j] >= r[j]){
				puts("0");
				break;
			}
		if(j < 6) continue;
		ll ans = 0;
		for(int S = 0; S < maxS; S++){
			int i = r[0], j = r[1], k = r[2], x = r[3], y = r[4], z = r[5];
			if(S & pw[0]) i = l[0];
            if(S & pw[1]) j = l[1];
            if(S & pw[2]) k = l[2];
            if(S & pw[3]) x = l[3];
            if(S & pw[4]) y = l[4];
            if(S & pw[5]) z = l[5];
			ll now = f[i][j][k][x][y][z];
			if(cnt[S]) ans -= now;
			else ans += now;
		}
		print(ans), putchar('\n');
	}
	return 0;
}
```

---

### 题解 5：题解：AT_abc465_f [ABC465F] Sjeltzer?

- 作者：Bestart（UID 1062290）
- 发布时间：2026-07-05 10:24
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/904k9eiz

为什么 F 会有高维前缀和板子。

---

因为作者并不会 FWT，所以也不会压位的高维前缀和，于是这篇题解是简单的容斥！

高维前缀和形如将第一维进行前缀和，再将第二维对第一维上的数进行前缀和，以三维为例，代码形如下面的东西：

```cpp
for(int a=1;a<=n;++a)
	for(int b=1;b<=n;++b)
		for(int c=1;c<=n;++c)
			s[a][b][c]+=s[a-1][b][c];
for(int a=1;a<=n;++a)
	for(int b=1;b<=n;++b)
		for(int c=1;c<=n;++c)
			s[a][b][c]+=s[a][b-1][c];
for(int a=1;a<=n;++a)
	for(int b=1;b<=n;++b)
		for(int c=1;c<=n;++c)
			s[a][b][c]+=s[a][b][c-1];
```

上面的东西用容斥就会很复杂，而正常高维前缀和就更好理解也更好写。

处理询问时先把第一维编号全部减 $1$，条件变为 $x_k\lt s_k\leq y_k$。

每一维都会产生交集，根据[容斥原理](https://oi-wiki.org/math/combinatorics/inclusion-exclusion-principle/#%E5%AE%9A%E4%B9%89)，我们可以得到答案的式子，式子太长，放在这里会影响观感，可在代码中查看。

实现时把所有编号都加上 $1$，避免处理 $-1$。

:::success[代码]

[ATcoder 提交记录](https://atcoder.jp/contests/abc465/submissions/77219978)。

```cpp
/*

Start Code At 2026-07-04 21:39:07 .

Code by Bestart (luogu uid : 1062290) .

*/

#include <bits/stdc++.h>
#define gc() (p1 == p2 && (p2 = (p1 = buf) + fread(buf , 1 , fread_cnt , stdin) , p1 == p2) ? EOF : *p1 ++)

using namespace std ;

using db    = double ;
using i128  = __int128 ;
using ll    = long long ;
using ldb   = long double ;
using uint  = unsigned int ;
using ui128 = unsigned __int128 ;
using ull   = unsigned long long ;

#define inline
//#define int long long

mt19937 rnd( chrono :: system_clock :: now() .time_since_epoch() .count() ) ;

const uint fread_cnt = 1 << 20 | 10 ;
const uint mod = 998244353 ;
const uint MN = 1e6 + 10 ;
const int inf = 1e9 + 7 ;
//const ll inf = 1e18 ;

char buf[fread_cnt] , *p1 = buf , *p2 = buf ;

template <typename T = int>
inline T read() 
{
	bool f = 0 ;  T x = 0 ;  char ch = gc() ;
	
	while(ch < '0' || ch > '9')  f ^= ch == '-' , ch = gc() ;
	while(ch >= '0' && ch <= '9')  x = (x << 3) + (x << 1) + (ch ^ 48) , ch = gc() ;
	
	return f ? -x : x ;
}


ull n , q , s[11][11][11][11][11][11] ;


inline bool solve() 
{
	
	cin >> n ;
	for(uint i = 1 ; i <= n ; ++ i) 
	{
		ull val ;
		string str ;
		cin >> str >> val ;
		uint a = str[0]^48 ;
		uint b = str[1]^48 ;
		uint c = str[2]^48 ;
		uint d = str[3]^48 ;
		uint e = str[4]^48 ;
		uint f = str[5]^48 ;
		++ a , ++ b , ++ c , ++ d , ++ e , ++ f ;
		s[a][b][c][d][e][f] = val ;
	}
	
	// 高贵的高维前缀和
	for(uint a = 1 ; a <= 10 ; ++ a) 
		for(uint b = 1 ; b <= 10 ; ++ b) 
			for(uint c = 1 ; c <= 10 ; ++ c) 
				for(uint d = 1 ; d <= 10 ; ++ d) 
					for(uint e = 1 ; e <= 10 ; ++ e) 
						for(uint f = 1 ; f <= 10 ; ++ f) 
							s[a][b][c][d][e][f] += s[a-1][b][c][d][e][f] ;
	
	for(uint a = 1 ; a <= 10 ; ++ a) 
		for(uint b = 1 ; b <= 10 ; ++ b) 
			for(uint c = 1 ; c <= 10 ; ++ c) 
				for(uint d = 1 ; d <= 10 ; ++ d) 
					for(uint e = 1 ; e <= 10 ; ++ e) 
						for(uint f = 1 ; f <= 10 ; ++ f) 
							s[a][b][c][d][e][f] += s[a][b-1][c][d][e][f] ;
	
	for(uint a = 1 ; a <= 10 ; ++ a) 
		for(uint b = 1 ; b <= 10 ; ++ b) 
			for(uint c = 1 ; c <= 10 ; ++ c) 
				for(uint d = 1 ; d <= 10 ; ++ d) 
					for(uint e = 1 ; e <= 10 ; ++ e) 
						for(uint f = 1 ; f <= 10 ; ++ f) 
							s[a][b][c][d][e][f] += s[a][b][c-1][d][e][f] ;
	
	for(uint a = 1 ; a <= 10 ; ++ a) 
		for(uint b = 1 ; b <= 10 ; ++ b) 
			for(uint c = 1 ; c <= 10 ; ++ c) 
				for(uint d = 1 ; d <= 10 ; ++ d) 
					for(uint e = 1 ; e <= 10 ; ++ e) 
						for(uint f = 1 ; f <= 10 ; ++ f) 
							s[a][b][c][d][e][f] += s[a][b][c][d-1][e][f] ;
	
	for(uint a = 1 ; a <= 10 ; ++ a) 
		for(uint b = 1 ; b <= 10 ; ++ b) 
			for(uint c = 1 ; c <= 10 ; ++ c) 
				for(uint d = 1 ; d <= 10 ; ++ d) 
					for(uint e = 1 ; e <= 10 ; ++ e) 
						for(uint f = 1 ; f <= 10 ; ++ f) 
							s[a][b][c][d][e][f] += s[a][b][c][d][e-1][f] ;
	
	for(uint a = 1 ; a <= 10 ; ++ a) 
		for(uint b = 1 ; b <= 10 ; ++ b) 
			for(uint c = 1 ; c <= 10 ; ++ c) 
				for(uint d = 1 ; d <= 10 ; ++ d) 
					for(uint e = 1 ; e <= 10 ; ++ e) 
						for(uint f = 1 ; f <= 10 ; ++ f) 
							s[a][b][c][d][e][f] += s[a][b][c][d][e][f-1] ;
	
	cin >> q ;
	for(uint i = 1 ; i <= q ; ++ i) 
	{
		string s1 , s2 ;
		cin >> s1 >> s2 ;
		uint a1 = s1[0]^48 , a2 = s2[0]^48 ;
		uint b1 = s1[1]^48 , b2 = s2[1]^48 ;
		uint c1 = s1[2]^48 , c2 = s2[2]^48 ;
		uint d1 = s1[3]^48 , d2 = s2[3]^48 ;
		uint e1 = s1[4]^48 , e2 = s2[4]^48 ;
		uint f1 = s1[5]^48 , f2 = s2[5]^48 ;
		++ a2 , ++ b2 , ++ c2 , ++ d2 , ++ e2 , ++ f2 ;  // 编号加 1
		
		ull val = 0 ;
		
		// 低贱的容斥
		val += s[a2][b2][c2][d2][e2][f2] ;  // 无交集
		val -= s[a1][b2][c2][d2][e2][f2]+s[a2][b1][c2][d2][e2][f2]+s[a2][b2][c1][d2][e2][f2]+s[a2][b2][c2][d1][e2][f2]+s[a2][b2][c2][d2][e1][f2]+s[a2][b2][c2][d2][e2][f1] ;  // 一维有交集
		val += s[a1][b1][c2][d2][e2][f2]+s[a1][b2][c1][d2][e2][f2]+s[a1][b2][c2][d1][e2][f2]+s[a1][b2][c2][d2][e1][f2]+s[a1][b2][c2][d2][e2][f1] ;
		val += s[a2][b1][c1][d2][e2][f2]+s[a2][b1][c2][d1][e2][f2]+s[a2][b1][c2][d2][e1][f2]+s[a2][b1][c2][d2][e2][f1] ;
		val += s[a2][b2][c1][d1][e2][f2]+s[a2][b2][c1][d2][e1][f2]+s[a2][b2][c1][d2][e2][f1] ;
		val += s[a2][b2][c2][d1][e1][f2]+s[a2][b2][c2][d1][e2][f1] ;
		val += s[a2][b2][c2][d2][e1][f1] ;  // 两维有交集
		val -= s[a1][b1][c1][d2][e2][f2]+s[a1][b1][c2][d1][e2][f2]+s[a1][b1][c2][d2][e1][f2]+s[a1][b1][c2][d2][e2][f1] ;
		val -= s[a1][b2][c1][d1][e2][f2]+s[a1][b2][c1][d2][e1][f2]+s[a1][b2][c1][d2][e2][f1] ;
		val -= s[a1][b2][c2][d1][e1][f2]+s[a1][b2][c2][d1][e2][f1] ;
		val -= s[a1][b2][c2][d2][e1][f1] ;
		val -= s[a2][b1][c1][d1][e2][f2]+s[a2][b1][c1][d2][e1][f2]+s[a2][b1][c1][d2][e2][f1] ;
		val -= s[a2][b1][c2][d1][e1][f2]+s[a2][b1][c2][d1][e2][f1] ;
		val -= s[a2][b1][c2][d2][e1][f1] ;
		val -= s[a2][b2][c1][d1][e1][f2]+s[a2][b2][c1][d1][e2][f1] ;
		val -= s[a2][b2][c1][d2][e1][f1] ;
		val -= s[a2][b2][c2][d1][e1][f1] ;  // 三维有交集
		val += s[a2][b2][c1][d1][e1][f1]+s[a2][b1][c2][d1][e1][f1]+s[a2][b1][c1][d2][e1][f1]+s[a2][b1][c1][d1][e2][f1]+s[a2][b1][c1][d1][e1][f2] ;
		val += s[a1][b2][c2][d1][e1][f1]+s[a1][b2][c1][d2][e1][f1]+s[a1][b2][c1][d1][e2][f1]+s[a1][b2][c1][d1][e1][f2] ;
		val += s[a1][b1][c2][d2][e1][f1]+s[a1][b1][c2][d1][e2][f1]+s[a1][b1][c2][d1][e1][f2] ;
		val += s[a1][b1][c1][d2][e2][f1]+s[a1][b1][c1][d2][e1][f2] ;
		val += s[a1][b1][c1][d1][e2][f2] ;  // 四维有交集（与两维刚好相反）
		val -= s[a2][b1][c1][d1][e1][f1]+s[a1][b2][c1][d1][e1][f1]+s[a1][b1][c2][d1][e1][f1]+s[a1][b1][c1][d2][e1][f1]+s[a1][b1][c1][d1][e2][f1]+s[a1][b1][c1][d1][e1][f2] ;  // 五维有交集（与一维刚好相反）
		val += s[a1][b1][c1][d1][e1][f1] ;  // 六维有交集（与一维刚好相反）
		
		if(a1 >= a2 || b1 >= b2 || c1 >= c2 || d1 >= d2 || e1 >= e2 || f1 >= f2)  val = 0 ;  // 不合法查询
		cout << val << '\n' ;
	}
	
	return 0 ;
}

signed main()
{
//	freopen(".in" , "r" , stdin) ;
//	freopen(".out" , "w" , stdout) ;
	
	cin.tie(0) -> sync_with_stdio(0) ;
	
//	system("fc .out .ans") ;
	
//	int t = 1 ;   cin >> t ;   while(t --)  solve() ;
	
//	while(!solve()) ;
	
	solve() ;
	
	return 0 ;
}
```

:::

---

### 题解 6：题解：AT_abc465_f [ABC465F] Sjeltzer?

- 作者：std__int64_t（UID 1713700）
- 发布时间：2026-07-07 20:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0zuv5up3

唐爆了，全是唐题。。。

[题目传送门](https://www.luogu.com.cn/problem/AT_abc465_f)。

首先我们假设字符串长度为 $2$，那么你发现它就是二位前缀和板子也是二位数点。然后我们仿照二维的思路做出六维前缀和 $p_{a1,a2,a3,a4,a5,a6}$ 表示第 $\forall 1\le i\le 6,s_x\le a_i$ 的个数，然后假设我们预处理完了，那么求答案的时候我们使用容斥原理，那么我们可以枚举 $a_i=\{x_i-1,y_i\}$，那么它对答案的贡献为 $p_{a_1,a_2,a_3,a_4,a_5,a_6}\times (-1)^{\sum_{i=1}^6 [a_i=y_i]}$。

然后就是前缀和预处理的问题了，我们不需要容斥，也不需要善良小精神（当我们需要使用 dfs 转移 dp 的时候我们可以把 dfs 展开），给大家讲一个应该没有人这么写的方法——逐维相加。就是先做 $p_{a1,a2,a3,a4,a5,a6}=p_{a1,a2,a3,a4,a5,a6}+p_{a1-1,a2,a3,a4,a5,a6}$，再做 $p_{a1,a2,a3,a4,a5,a6}=p_{a1,a2,a3,a4,a5,a6}+p_{a1,a2-1,a3,a4,a5,a6}$ 依此类推就行了。

[submissions](https://atcoder.jp/contests/abc465/submissions/77207025)。

---

### 题解 7：题解：AT_abc465_f [ABC465F] Sjeltzer?

- 作者：#SUSPENDED#（UID 1152799）
- 发布时间：2026-07-07 14:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/71u8i5bp

出题人是受了什么刺激，竟然将六维前缀和放在了比赛的 F。下文将一维的长度记为 $n$，维数记为 $k$。

我们仿照高维前缀和的做法，交替滚动维度做前缀和，这一部分是 $O(kn^k)$ 的。

每一次做区间查询的时候，直接容斥。首先枚举子集，设 $0/1$ 表示这个数是较大的还是较小的，记枚举到的集合为 $S$。容斥系数是什么？我们先从简单情况入手。令 $f(S)$ 表示前缀和数组中下标 $S$ 的值。

- 一维前缀和：$ans=f(0)-f(1)$。
- 二维前缀和：$ans=f(00)-f(01)-f(10)+f(11)$。

到现在也可以看出一个大概了，容斥系数是 $(-1)^{\operatorname{cnt}(S)}$，$\operatorname{cnt}$ 表示其中 $1$ 的个数。证明就是直接套容斥公式。值得注意的一点是可能会存在查询区间在某一维上 $l>r$ 的情况，这种情况直接输出 $0$。代码实现如下，时间复杂度 $O(kn^k+q2^k)$：

```cpp
#include <bits/stdc++.h>
#define int long long 
#define endl '\n'
using namespace std;

int n, a[10][10][10][10][10][10], v, q;
string s, q1, q2;

int Q(int a, int b, int c, int d, int e, int f) {
	if(a == -1 || b == -1 || c == -1 || d == -1 || e == -1 || f == -1) return 0;
	return ::a[a][b][c][d][e][f]; 
}

signed main() {
	ios :: sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> n;
	for(int i = 1; i <= n; i ++ ) {
		cin >> s >> v;
		a[s[0] - '0'][s[1] - '0'][s[2] - '0'][s[3] - '0'][s[4] - '0'][s[5] - '0']= v;
	}
	for(int i = 1; i <= 6; i ++ )
		for(int r1 = (i == 1); r1 < 10; r1 ++ )
			for(int r2 = (i == 2); r2 < 10; r2 ++ )
				for(int r3 = (i == 3); r3 < 10; r3 ++ )
					for(int r4 = (i == 4); r4 < 10; r4 ++ )
						for(int r5 = (i == 5); r5 < 10; r5 ++ )
							for(int r6 = (i == 6); r6 < 10; r6 ++ )
								a[r1][r2][r3][r4][r5][r6] += 
								a[r1 - (i == 1)][r2 - (i == 2)][r3 - (i == 3)][r4 - (i == 4)][r5 - (i == 5)][r6 - (i == 6)]; 
	cin >> q;
	for(int i = 1; i <= q; i ++ ) {
		int ans = 0;
		cin >> q1 >> q2;
		int x[6][2] = {{q1[0] - '0', q2[0] - '0'},
			{q1[1] - '0', q2[1] - '0'}, 
			{q1[2] - '0', q2[2] - '0'},
			{q1[3] - '0', q2[3] - '0'}, 
			{q1[4] - '0', q2[4] - '0'}, 
			{q1[5] - '0', q2[5] - '0'}};
		for(int i = 0; i < 6; i ++ ) {
			if(x[i][0] > x[i][1]) {
				cout << "0\n";
				goto nexr;
			}
			x[i][0] -- ;
		}
		for(int S = 0; S < (1 << 6); S ++ ) {
			int p[6];
			for(int i = 0; i < 6; i ++ ) p[i] = (S >> i) & 1;
			int k = Q(x[0][p[0]], x[1][p[1]], x[2][p[2]], x[3][p[3]], x[4][p[4]], x[5][p[5]]);
			if(__builtin_popcount(S) & 1) ans -= k;
			else ans += k;
		}
		cout << ans << endl;
		nexr : ;
	}
	return 0;
} 
```

---

### 题解 8：ABC465 F 题解

- 作者：Sakument_tree（UID 786914）
- 发布时间：2026-07-05 11:18
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/iery8asr

### 记号约定

以下涉及位数时均指用前导零补全到 $6$ 位后的位数。

以下使用 $s_i$ 表示整数 $s$ 的从左到右第 $i$ 位。例如 $s=001234$，则 $s_4=2$。

### 题意简述

有 $n(n\le 3\times 10^5)$ 个物品，每个物品有一个六位的编号和一个权值，每个物品的编号互不相同，有 $q(q\le 3\times 10^5)$ 次询问，每次询问给定两个六位整数 $x,y$，求所有编号 $s$ 满足以下条件的物品权值之和：
- $\forall 1\le i \le 6,x_i\le s_i \le y_i.$

### 解法分析

我们考虑把编号拆成前三位和后三位，将后三位视为一个三维空间中的坐标，则只需要枚举所有可能的前三位，后三位使用三维前缀和即可。

令 $A_{f,i,j,k}$ 表示前三位为 $f$，后三位分别为 $i,j,k$ 的物品的权值，如果不存在这样的物品，则对应值为 $0$。

令 $S_{f,i,j,k}$ 表示前三位为 $f$，后三位满足 $s_4 \le i,s_5 \le j,s_6 \le k$ 的所有物品的权值和，显然其后三维满足前缀和的性质，可以使用三维前缀和公式计算：

$$
S_{f,i,j,k}=A_{f,i,j,k}\\
+S_{f,i,j,k-1}+S_{f,i,j-1,k}+S_{f,i-1,j,k}\\
-S_{f,i,j-1,k-1}-S_{f,i-1,j,k-1}-S_{f,i-1,j-1,k}\\
+S_{f,i-1,j-1,k-1}
$$

特别地，当 $i,j,k$ 中任意一个小于 $0$ 时，$S_{f,i,j,k}=0$。

我们预处理出数组 $S$，每次询问时，首先特判 $x$ 存在某一位大于 $y$ 的对应位的情况，直接输出 $0$，否则答案为：

$$
\sum_{i=x_1}^{y_1}\sum_{j=x_2}^{y_2}\sum_{k=x_3}^{y_3}F(100i+10j+k)
$$

其中

$$
F(l)=S_{l,y_4,y_5,y_6}\\
-S_{l,y_4,y_5,x_6-1}-S_{l,y_4,x_5-1,y_6}-S_{l,x_4-1,y_5,y_6}\\
+S_{l,y_4,x_5-1,x_6-1}+S_{l,x_4-1,y_5,x_6-1}+S_{l,x_4-1,x_5-1,y_6}\\
-S_{l,x_4-1,x_5-1,x_6-1}
$$

即子立方体和。

### 复杂度分析

设 $B$ 为编号的进制数，在此题中 $B=10$。

则此算法的时间复杂度为 $O(n+B^6+qB^3)\approx 5\times 10^8$，空间复杂度为 $O(B^6)\approx 10^6$。

~得益于 AT 神机的加持~，可以通过此题。

### 代码实现

为方便实现，以下代码中的`a[f][i][j][k]` 表示上文的 $A_{f,i-1,j-1,k-1}$，`pfs[f][i][j][k]` 表示 $S_{f,i-1,j-1,k-1}$。

[AC Submission](https://atcoder.jp/contests/abc465/submissions/77221683)

:::success[AC Code]

```cpp
#include<bits/stdc++.h>
using namespace std;
using ull=unsigned long long;
int n,m,u,v;
ull a[1010][11][11][11],pfs[1010][11][11][11];
int main(){
    cin.tie(nullptr)->sync_with_stdio(false);
    cin>>n;
    while(n--){
        cin>>u>>v;
        int f=u/1000;
        int d1=u%1000/100;
        int d2=u%100/10;
        int d3=u%10;
        a[f][d1+1][d2+1][d3+1]+=v;
    }
    for(int f=0;f<1000;f++){
        for(int i=1;i<=10;i++)
            for(int j=1;j<=10;j++)
                for(int k=1;k<=10;k++){
                    pfs[f][i][j][k]=
                    a[f][i][j][k]
                    +pfs[f][i][j][k-1]
                    +pfs[f][i][j-1][k]
                    +pfs[f][i-1][j][k]
                    -pfs[f][i][j-1][k-1]
                    -pfs[f][i-1][j][k-1]
                    -pfs[f][i-1][j-1][k]
                    +pfs[f][i-1][j-1][k-1];
                }
    }
    cin>>m;
    while(m--){
        cin>>u>>v;
        int f=u/1000;
        int d1=u%1000/100+1;
        int d2=u%100/10+1;
        int d3=u%10+1;
        int f_=v/1000;
        int d1_=v%1000/100+1;
        int d2_=v%100/10+1;
        int d3_=v%10+1;
        if(d1>d1_||d2>d2_||d3>d3_){
            cout<<"0\n";
            continue;
        }
        auto F=[&](int l){
            return 
            +pfs[l][d1_][d2_][d3_]
            -pfs[l][d1-1][d2_][d3_]
            -pfs[l][d1_][d2-1][d3_]
            -pfs[l][d1_][d2_][d3-1]
            +pfs[l][d1-1][d2_][d3-1]
            +pfs[l][d1_][d2-1][d3-1]
            +pfs[l][d1-1][d2-1][d3_]
            -pfs[l][d1-1][d2-1][d3-1];
        };
        int c1=f%1000/100;
        int c2=f%100/10;
        int c3=f%10;
        int c1_=f_%1000/100;
        int c2_=f_%100/10;
        int c3_=f_%10;
        if(c1>c1_||c2>c2_||c3>c3_){
            cout<<"0\n";
            continue;
        }
        ull res=0;
        for(int i=c1;i<=c1_;i++)
            for(int j=c2;j<=c2_;j++)
                for(int k=c3;k<=c3_;k++)
                    res+=F(i*100+j*10+k);
        cout<<res<<'\n';
    }
}
```
:::

:::info[讲个笑话]

![](https://cdn.luogu.com.cn/upload/image_hosting/w7bo0n98.png)

赛时因为这个没调出来，perf 直接少了 600+，痛失第一次蓝色 perf。

:::

---

### 题解 9：题解：AT_abc465_f [ABC465F] Sjeltzer?

- 作者：ssy666666（UID 1305759）
- 发布时间：2026-07-07 13:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wcek6f4z

先考虑降维怎么做。

- 一维

前缀和板子。

- 二维

这个就有点意思了，你可以暴力使用可持久化线段树来做。但是这很不好拓展到六维。

更简单的做法当然是前缀和。

![二位前缀和介绍](https://cdn.luogu.com.cn/upload/image_hosting/22j1xzue.png)

以这个为例，设第 $i$ 行第 $j$ 个格子的数为 $l_{i,j}$，假设我们要求红色部分的和，令：

$$sum_{i,j}=\sum_{k=1}^i \sum_{p=1}^j l_{i,j}$$

这个东西显然可以递推，当我们要求 $sum_{i,j}$，此时我们已经推完了前 $i-1$ 行和第 $i$ 行前 $j-1$ 个的 $sum$ 值，那么，$sum_{i,j}=sum_{i-1,j}+sum_{i,j-1}+l_{i,j}-sum_{i-1,j-1}$。

故答案为 $sum_{4,5} - sum_{4,2} - sum_{1,5} + sum_{1,2}$。

因此，当我们有一个数字字符串 $\overline{ab}$，权值为 $v$，我们就在 $l_{a,b}$ 加上 $v$，查询就相当于矩阵查。

从容斥的角度，这就相当于“全集”减去“$a$ 不符合条件或 $b$ 不符合条件”再加上 “$a,b$ 都不符合条件的”。

- 六维

可以发现原理是一样的，仍然考虑容斥即可。具体的可以看代码。

## AC Code

赛时铸币了，写的六维树状数组，~我说六维树状数组比六维前缀和好写你信吗~。但是容斥部分是一样的。

```cpp
#include<bits/stdc++.h>
#define int long long
#define lowbit(x) (x & (-x))
using namespace std ;
const int MAXN = 15 ;
int tr[MAXN][MAXN][MAXN][MAXN][MAXN][MAXN] ;
struct Node {
	int a , b , c , d , e , f ;
};
void add(Node u , int val) {
	for (int i1 = u.a ; i1 <= 10 ; i1 += lowbit(i1)) {
		for (int i2 = u.b ; i2 <= 10 ; i2 += lowbit(i2)) {
			for (int i3 = u.c ; i3 <= 10 ; i3 += lowbit(i3)) {
				for (int i4 = u.d ; i4 <= 10 ; i4 += lowbit(i4)) {
					for (int i5 = u.e ; i5 <= 10 ; i5 += lowbit(i5)) {
						for (int i6 = u.f ; i6 <= 10 ; i6 += lowbit(i6)) {
							tr[i1][i2][i3][i4][i5][i6] += val ;
						}
					}
				}
			}
		}
	}
}

int query(Node u) {
	int ans = 0 ;
	for (int i1 = u.a ; i1 > 0 ; i1 -= lowbit(i1)) {
		for (int i2 = u.b ; i2 > 0 ; i2 -= lowbit(i2)) {
			for (int i3 = u.c ; i3 > 0 ; i3 -= lowbit(i3)) {
				for (int i4 = u.d ; i4 > 0 ; i4 -= lowbit(i4)) {
					for (int i5 = u.e ; i5 > 0 ; i5 -= lowbit(i5)) {
						for (int i6 = u.f ; i6 > 0 ; i6 -= lowbit(i6)) {
							ans += tr[i1][i2][i3][i4][i5][i6] ;
						}
					}
				}
			}
		}
	}
	return ans ;
}

Node sepa(int d) {
	Node h ;
	h.f = d % 10 + 1 ;
	d /= 10 ;
	h.e = d % 10 + 1 ;
	d /= 10 ;
	h.d = d % 10 + 1 ;
	d /= 10 ;
	h.c = d % 10 + 1 ;
	d /= 10 ;
	h.b = d % 10 + 1 ;
	d /= 10 ;
	h.a = d + 1 ;
	return h ;
}
signed main()
{
//	freopen("" , "r" , stdin) ;
//	freopen("" , "w" , stdout) ;
	
	ios::sync_with_stdio(0) ;
	cin.tie(0) ;
	cout.tie(0) ;
	
	int n ;
	cin >> n ;
	for (int i = 1 ; i <= n ; i ++) {
		Node p ;
		int s , v ;
		cin >> s >> v ;
		
		p = sepa(s) ;
		
		add(p , v) ;
	}
	
	int q ;
	cin >> q ;
	while (q--) {
		int x , y ;
		cin >> x >> y ;
		
		Node l , b ;
		l = sepa(x) ;
		b = sepa(y) ;
		
		if (l.a > b.a or l.b > b.b or l.c > b.c or l.d > b.d or l.e > b.e or l.f > b.f) {
			cout << 0 << "\n" ;
			continue ;
		}
		
		int ans = 0 ;
		
		Node c ;
		
		int flag = 0 ;
		for (int i1 = 0 ; i1 <= 1 ; i1 ++) {
			if (i1 == 0)	c.a = b.a ;
			else	c.a = l.a - 1 ;
			
			flag ^= i1 ;
			for (int i2 = 0 ; i2 <= 1 ; i2 ++) {
				if (i2 == 0)	c.b = b.b ;
				else	c.b = l.b - 1 ;
				
				flag ^= i2 ;
				for (int i3 = 0 ; i3 <= 1 ; i3 ++) {
					if (i3 == 0)	c.c = b.c ;
					else	c.c = l.c - 1 ;
					
					flag ^= i3 ;
					for (int i4 = 0 ; i4 <= 1 ; i4 ++) {
						if (i4 == 0)	c.d = b.d ;
						else	c.d = l.d - 1 ;
						
						flag ^= i4 ;
						for (int i5 = 0 ; i5 <= 1 ; i5 ++) {
							if (i5 == 0)	c.e = b.e ;
							else	c.e = l.e - 1 ;
							
							flag ^= i5 ;
							for (int i6 = 0 ; i6 <= 1 ; i6 ++) {
								if (i6 == 0)	c.f = b.f ;
								else	c.f = l.f - 1 ;
								
								flag ^= i6 ;
								
								int num = query(c) ;
								if (flag)	ans -= num ;
								else	ans += num ;
								
								flag ^= i6 ;
							}
							
							flag ^= i5 ;
						}
						
						flag ^= i4 ;
					}
					
					flag ^= i3 ;
				}
				
				flag ^= i2 ;
			}
			
			flag ^= i1 ;
		}
		
		cout << max(ans , 0ll) << "\n" ;
	}
	
	
	return 0 ;
}

```

---

### 题解 10：题解：AT_abc465_f [ABC465F] Sjeltzer?

- 作者：ToastBread（UID 545809）
- 发布时间：2026-07-07 15:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r7n2baai

## 题解

显然这个六位数应该拆开为六个一位数来理解。

考虑两个数字的情况，此时 $\overline{ab}$ 到 $\overline{cd}$ 就相当于平面上左端点为 $(a,b)$，右端点为 $(c,d)$ 的矩形内所有点的权值和。这个问题是二维前缀和板子。

扩展到三维，发现这是一个求长方体内所有点权值和的问题。这个显然也是前缀和板子。

不断扩展，我们发现这是一个求六维超矩形内所有点权值和的问题。这个可以六维前缀和做。

至于前缀和公式的推导，详见 [OI-Wiki](https://oi-wiki.org/basic/prefix-sum/#%E4%BA%8C%E7%BB%B4%E5%A4%9A%E7%BB%B4%E5%89%8D%E7%BC%80%E5%92%8C)。

## 代码

细节较多，注意不要写错。

:::info[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define homo_number 114514
#define int long long
//六维前缀和 
int n,v,q,su[11][11][11][11][11][11],mnl[11],mnr[11],ppk,np[11],ncnt,ans; 
string s,l,r;
signed main()
{
	cin>>n;
	for(int i = 1; i <= n; i++)
	{
		cin>>s>>v;
		su[s[0]-'0'+1][s[1]-'0'+1][s[2]-'0'+1][s[3]-'0'+1][s[4]-'0'+1][s[5]-'0'+1]+=v;
	}
	for(int p1 = 1; p1 <= 10; p1++)
	{
		for(int p2 = 1; p2 <= 10; p2++)
		{
			for(int p3 = 1; p3 <= 10; p3++)
			{
				for(int p4 = 1; p4 <= 10; p4++)
				{
					for(int p5 = 1; p5 <= 10; p5++)
					{
						for(int p6 = 1; p6 <= 10; p6++)
						{
							su[p1][p2][p3][p4][p5][p6]+=su[p1-1][p2][p3][p4][p5][p6];
						}
					}
				}
			}
		}
	}
	for(int p1 = 1; p1 <= 10; p1++)
	{
		for(int p2 = 1; p2 <= 10; p2++)
		{
			for(int p3 = 1; p3 <= 10; p3++)
			{
				for(int p4 = 1; p4 <= 10; p4++)
				{
					for(int p5 = 1; p5 <= 10; p5++)
					{
						for(int p6 = 1; p6 <= 10; p6++)
						{
							su[p1][p2][p3][p4][p5][p6]+=su[p1][p2-1][p3][p4][p5][p6];
						}
					}
				}
			}
		}
	}
	for(int p1 = 1; p1 <= 10; p1++)
	{ 
		for(int p2 = 1; p2 <= 10; p2++)
		{
			for(int p3 = 1; p3 <= 10; p3++)
			{
				for(int p4 = 1; p4 <= 10; p4++)
				{
					for(int p5 = 1; p5 <= 10; p5++)
					{
						for(int p6 = 1; p6 <= 10; p6++)
						{
							su[p1][p2][p3][p4][p5][p6]+=su[p1][p2][p3-1][p4][p5][p6];
						}
					}
				}
			}
		}
	}
	for(int p1 = 1; p1 <= 10; p1++)
	{
		for(int p2 = 1; p2 <= 10; p2++)
		{
			for(int p3 = 1; p3 <= 10; p3++)
			{
				for(int p4 = 1; p4 <= 10; p4++)
				{
					for(int p5 = 1; p5 <= 10; p5++)
					{
						for(int p6 = 1; p6 <= 10; p6++)
						{
							su[p1][p2][p3][p4][p5][p6]+=su[p1][p2][p3][p4-1][p5][p6];
						}
					}
				}
			}
		}
	}
	for(int p1 = 1; p1 <= 10; p1++)
	{
		for(int p2 = 1; p2 <= 10; p2++)
		{
			for(int p3 = 1; p3 <= 10; p3++)
			{
				for(int p4 = 1; p4 <= 10; p4++)
				{
					for(int p5 = 1; p5 <= 10; p5++)
					{
						for(int p6 = 1; p6 <= 10; p6++)
						{
							su[p1][p2][p3][p4][p5][p6]+=su[p1][p2][p3][p4][p5-1][p6];
						}
					}
				}
			}
		}
	}
	for(int p1 = 1; p1 <= 10; p1++)
	{
		for(int p2 = 1; p2 <= 10; p2++)
		{
			for(int p3 = 1; p3 <= 10; p3++)
			{
				for(int p4 = 1; p4 <= 10; p4++)
				{
					for(int p5 = 1; p5 <= 10; p5++)
					{
						for(int p6 = 1; p6 <= 10; p6++)
						{
							su[p1][p2][p3][p4][p5][p6]+=su[p1][p2][p3][p4][p5][p6-1];
						}
					}
				}
			}
		}
	}
	cin>>q;
	while(q--)
	{
		cin>>l>>r;
		for(int j = 0; j <= 5; j++) mnl[j+1]=l[j]-'0'+1;
		for(int j = 0; j <= 5; j++) mnr[j+1]=r[j]-'0'+1;
		bool flg=1;
		for(int j = 1; j <= 6; j++)
		{
			if(mnl[j]>mnr[j]) flg=0;
		}
		if(flg==0)
		{
			cout<<"0\n";
			continue;
		}
		ans=0;
		for(int j = 0; j <= 63; j++)
		{
			ncnt=0;
			if(j&1)
			{
				np[1]=mnl[1]-1;
				ncnt++;
			}
			else
			{
				np[1]=mnr[1];
			}
			if(j&2)
			{
				np[2]=mnl[2]-1;
				ncnt++;
			}
			else
			{
				np[2]=mnr[2];
			}
			if(j&4)
			{
				np[3]=mnl[3]-1;
				ncnt++;
			}
			else
			{
				np[3]=mnr[3];
			}
			if(j&8)
			{
				np[4]=mnl[4]-1;
				ncnt++;
			}
			else
			{
				np[4]=mnr[4];
			}
			if(j&16)
			{
				np[5]=mnl[5]-1;
				ncnt++;
			}
			else
			{
				np[5]=mnr[5];
			}
			if(j&32)
			{
				np[6]=mnl[6]-1;
				ncnt++;
			}
			else
			{
				np[6]=mnr[6];
			}
			if(np[1]<=0||np[2]<=0||np[3]<=0||np[4]<=0||np[5]<=0||np[6]<=0) continue; 
			if(ncnt&1) ans-=su[np[1]][np[2]][np[3]][np[4]][np[5]][np[6]];
			else ans+=su[np[1]][np[2]][np[3]][np[4]][np[5]][np[6]];
		}
		cout<<ans<<'\n';
	}
	return 0;
}
```

---

### 题解 11：题解：AT_abc465_f [ABC465F] Sjeltzer?

- 作者：lg_lgs（UID 1798640）
- 发布时间：2026-07-08 21:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8i116f7y

# 题解 AT_abc465_f
## 题目大意
你有 $n$ 个 $6$ 位数字串，$q$ 次询问，每次给出两个 $6$ 位数字串 $x$ 和 $y$，求满足 $\forall i \in \set{1,2,3,4,5,6},x_i \le s_i \le y_i$ 的数字串个数。
## 题目分析
乍一看，你需要求满足 $12$ 个偏序关系的数字串个数。~???~但这是完全没有必要的，因为每一维的大小均为 $10$，也就是说，你可以用一个 $10$ 进制的 $6$ 维数字串来表示每一个状态，虽然好像说了废话，但这很重要，代表着我们可以把这个恶心的偏序关系塞到一个较小范围的状态里。

好的，现在开始考虑问题，怎么刻画状态间的大小关系。首先考虑一个弱化问题，仅有 $y$ 的限制。再弱化，只有 $1$ 位数字该怎么做？**前缀和**。$2$ 位呢？**二维前缀和**。多维呢？简单，扩展到**高维前缀和**即可。

具体的，我们钦定现在对第 $i$ 维做前缀和，类似一维，对每个状态累加第 $i$ 维比它小 $1$ 的状态。
```
for(int i=0;i<6;i++){
  //钦定每一维
  int w=pow10[i];
  for(int mask=0;mask<1000000;mask++){
    int d=mask/pow10[i]%10;//枚举每一个状态
    if(d>0) pre[mask]+=pre[mask-pow10[i]];//累加比他小1的数据
  }
}
```
现在 $pre[y]$ 就是比 $y$ 小的数字个数。

现在再考虑 $x$ 的限制，思考我们直接拿 $pre[y]$ 算有什么影响，很明显算多了，去掉一些不满足其中一个限制的数，又去多了，你再加上不满足其中两个限制的，然后……  
没错，这就是容斥原理，也是高维前缀和计算高维立方体权值和的方法。
```
int query(int L[],int R[]){
	int ans=0;
	for(int i=0;i<6;i++){
		if(L[i]>R[i]) return 0;
	}
	for(int mask=0;mask<(1<<6);mask++){
		bool ok=1;int cnt=0;
		for(int i=0;i<6;i++){
			if((mask>>i)&1){
				d[i]=L[i]-1;
				cnt++;
			}else{
				d[i]=R[i];
			}if(d[i]<0){ok=0;break;}
		}
		if(!ok) continue;
		if(cnt%2==0) ans+=pre[getidx(d)];
		else ans-=pre[getidx(d)];
	}
	return ans;
}
```
总之就这样。

---

### 题解 12：题解：AT_abc465_f [ABC465F] Sjeltzer?

- 作者：Hsl_Beat（UID 816987）
- 发布时间：2026-07-05 10:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5fp8nrb6

[书接上回](https://www.luogu.com.cn/article/nm7vi0il)

于是发现字符串长度才到 $6$，然后赛时就把那篇题解的代码改了改继续用一堆树状数组套起来维护前缀和。

然后查询的时候容斥一下就可以。

注意题目要求里面没说查询的 $x$ 是不超过 $y$ 的，否则就会像我一样爽吃 $5$ 发。

不卡常会挂。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
struct fenwick
{
    int bit[11][11][11][11][11][11];
    void init() {
        memset(bit, 0, sizeof(bit));
    }
    int lowbit(int x) {
        return x & (-x);
    }
    void update(vector<int> v, int val) {
        for (int i1 = v[0]; i1 < 11; i1 += lowbit(i1)) {
            for (int i2 = v[1]; i2 < 11; i2 += lowbit(i2)) {
                for (int i3 = v[2]; i3 < 11; i3 += lowbit(i3)) {
                    for (int i4 = v[3]; i4 < 11; i4 += lowbit(i4)) {
                        for (int i5 = v[4]; i5 < 11; i5 += lowbit(i5)) {
                            for (int i6 = v[5]; i6 < 11; i6 += lowbit(i6)) {
                                bit[i1][i2][i3][i4][i5][i6] += val;
                            }
                        }
                    }
                }
            }
        }
    }
    int query(vector<int> v) {
        int res = 0;
        for (int i1 = v[0]; i1 > 0; i1 -= lowbit(i1)) {
            for (int i2 = v[1]; i2 > 0; i2 -= lowbit(i2)) {
                for (int i3 = v[2]; i3 > 0; i3 -= lowbit(i3)) {
                    for (int i4 = v[3]; i4 > 0; i4 -= lowbit(i4)) {
                        for (int i5 = v[4]; i5 > 0; i5 -= lowbit(i5)) {
                            for (int i6 = v[5]; i6 > 0; i6 -= lowbit(i6)) {
                                res += bit[i1][i2][i3][i4][i5][i6];
                            }
                        }
                    }
                }
            }
        }
        return res;
    }
};
signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);
    int n;
    cin >> n;
    fenwick bit;
    bit.init();
    for (int i = 0; i < n; ++i) {
        string tp;
        cin >> tp;
        vector<int> s(6);
        for (int j = 0; j < 6; ++j) {
            s[j] = tp[j] - '0' + 1;
        }
        int x;
        cin >> x;
        bit.update(s, x);
    }
    int q;
    cin >> q;
    while (q--) {
        string x, y;
        cin >> x >> y;
        bool flag = 0;
        for (int i = 0; i < 6; ++i) {
            if (y[i] < x[i]) {
                cout << 0 << '\n';
                flag = 1;
                break;
            }
        }
        if (flag) {
            continue;
        }
        vector<int> a(6), b(6);
        for (int i = 0; i < 6; ++i) {
            a[i] = x[i] - '0' + 1;
            b[i] = y[i] - '0' + 1;
        }
        int ans = 0;
        for (int i1 = 0; i1 < 2; i1++) {
            for (int i2 = 0; i2 < 2; i2++) {
                for (int i3 = 0; i3 < 2; i3++) {
                    for (int i4 = 0; i4 < 2; i4++) {
                        for (int i5 = 0; i5 < 2; i5++) {
                            for (int i6 = 0; i6 < 2; i6++) {
                                int tp = (i1 + i2 + i3 + i4 + i5 + i6) % 2 == 0 ? 1 : -1;
                                vector<int> v = {i1 ? a[0] - 1 : b[0], i2 ? a[1] - 1 : b[1], i3 ? a[2] - 1 : b[2], i4 ? a[3] - 1 : b[3], i5 ? a[4] - 1 : b[4], i6 ? a[5] - 1 : b[5]};
                                bool flag = 1;
                                for (int i7 = 0; i7 < 6; i7++) {
                                    if (v[i7] < 1) {
                                        flag = 0;
                                    }
                                }
                                if (flag) {
                                    ans += tp * bit.query(v);
                                }
                            }
                        }
                    }
                }
            }
        }
        cout << ans << '\n';
    }
    return 0;
}
```

---

### 题解 13：题解：AT_abc465_f [ABC465F] Sjeltzer?

- 作者：lw393（UID 1033990）
- 发布时间：2026-07-08 11:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tkahkbj9

前缀和，考虑把每个数位都拆成一维。

这样我们就定义 $f_{a_1,a_2,\cdots,a_6}$，表示每一位都要小于状态中对应位的所有 $S$ 对应的 $V$ 的和。

然后我们考虑怎么处理出这个大于等于某个数的限制。

我们考虑容斥，假设 $F_x$ 表示恰有 $x$ 位满足，$G_x$ 表示钦定了 $x$ 位不满足，我们直接二项式反演就行了。

其实也不用这么麻烦，直接枚举钦定的不满足的子集，容斥系数就是 $(-1)^{|S|}$。

时间复杂度做到 $O(10^{|S|}\times|S| + q2^{|S|})$，$|S| = 6$。

---

### 题解 14：题解：AT_abc465_f [ABC465F] Sjeltzer?

- 作者：AeeE5x（UID 708516）
- 发布时间：2026-07-07 19:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fj15udhd

## 前言

Code Size：2932 Byte。

## Solution

模板六维前缀和。

根据高维差分的结论，每个维度有两个取值 $l-1$、$r$。

枚举 $2^6$ 种下标，容斥计算即可。

## Code

:::success[代码]
```cpp
#include<bits/stdc++.h>
#define inf 0x3f3f3f3f
#define infll 0x3f3f3f3f3f3f3f3fll
using namespace std;

int n,m;
long long a[10][10][10][10][10][10];

long long calc(int ap0,int ap1,int ap2,int ap3,int ap4,int ap5,int bp0,int bp1,int bp2,int bp3,int bp4,int bp5){
    if(ap0>bp0||ap1>bp1||ap2>bp2||ap3>bp3||ap4>bp4||ap5>bp5) return 0;
    long long ans=0;
    for(int b=0;b<(1<<6);b++){
        int p0=(b>>0)&1?ap0-1:bp0;
        int p1=(b>>1)&1?ap1-1:bp1;
        int p2=(b>>2)&1?ap2-1:bp2;
        int p3=(b>>3)&1?ap3-1:bp3;
        int p4=(b>>4)&1?ap4-1:bp4;
        int p5=(b>>5)&1?ap5-1:bp5;
        if(p0<0||p1<0||p2<0||p3<0||p4<0||p5<0) continue;
        ans+=(__builtin_popcount(b)&1?-1:1)*a[p0][p1][p2][p3][p4][p5];
    }
    return ans;
}

int main(){
    cin.tie(0)->sync_with_stdio(false);
    
    cin>>n;
    for(int i=1;i<=n;i++){
        string s;cin>>s;long long v;cin>>v;
        a[s[0]^48][s[1]^48][s[2]^48][s[3]^48][s[4]^48][s[5]^48]+=v;
    }

    for(int p0=1;p0<10;p0++) for(int p1=0;p1<10;p1++) for(int p2=0;p2<10;p2++) for(int p3=0;p3<10;p3++) for(int p4=0;p4<10;p4++) for(int p5=0;p5<10;p5++) a[p0][p1][p2][p3][p4][p5]+=a[p0-1][p1][p2][p3][p4][p5];
    for(int p0=0;p0<10;p0++) for(int p1=1;p1<10;p1++) for(int p2=0;p2<10;p2++) for(int p3=0;p3<10;p3++) for(int p4=0;p4<10;p4++) for(int p5=0;p5<10;p5++) a[p0][p1][p2][p3][p4][p5]+=a[p0][p1-1][p2][p3][p4][p5];
    for(int p0=0;p0<10;p0++) for(int p1=0;p1<10;p1++) for(int p2=1;p2<10;p2++) for(int p3=0;p3<10;p3++) for(int p4=0;p4<10;p4++) for(int p5=0;p5<10;p5++) a[p0][p1][p2][p3][p4][p5]+=a[p0][p1][p2-1][p3][p4][p5];
    for(int p0=0;p0<10;p0++) for(int p1=0;p1<10;p1++) for(int p2=0;p2<10;p2++) for(int p3=1;p3<10;p3++) for(int p4=0;p4<10;p4++) for(int p5=0;p5<10;p5++) a[p0][p1][p2][p3][p4][p5]+=a[p0][p1][p2][p3-1][p4][p5];
    for(int p0=0;p0<10;p0++) for(int p1=0;p1<10;p1++) for(int p2=0;p2<10;p2++) for(int p3=0;p3<10;p3++) for(int p4=1;p4<10;p4++) for(int p5=0;p5<10;p5++) a[p0][p1][p2][p3][p4][p5]+=a[p0][p1][p2][p3][p4-1][p5];
    for(int p0=0;p0<10;p0++) for(int p1=0;p1<10;p1++) for(int p2=0;p2<10;p2++) for(int p3=0;p3<10;p3++) for(int p4=0;p4<10;p4++) for(int p5=1;p5<10;p5++) a[p0][p1][p2][p3][p4][p5]+=a[p0][p1][p2][p3][p4][p5-1];

    cin>>m;
    while(m--){
        string s;cin>>s;
        int ap0=s[0]^48,ap1=s[1]^48,ap2=s[2]^48,ap3=s[3]^48,ap4=s[4]^48,ap5=s[5]^48;
        cin>>s;
        int bp0=s[0]^48,bp1=s[1]^48,bp2=s[2]^48,bp3=s[3]^48,bp4=s[4]^48,bp5=s[5]^48;
        cout<<calc(ap0,ap1,ap2,ap3,ap4,ap5,bp0,bp1,bp2,bp3,bp4,bp5)<<"\n";
    }
    
    # ifdef KarmaticEnding
    cerr<<"\n\033[1;38;2;234;200;225mUsed time: "<<clock()*1.0/CLOCKS_PER_SEC<<"s.\033[0m\n";
    # endif
    return 0;
}
```
:::

---

### 题解 15：题解：AT_abc465_f [ABC465F] Sjeltzer?

- 作者：chenyuan3（UID 559528）
- 发布时间：2026-07-07 17:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/o4tqgx1b

$\gdef\s#1{\sum_{i_#1=l_#1}^{r_#1}}$我们可以用前缀和求 $\sum_{i=l}^ra_i$，可以用二维前缀和求 $\s1\s2a_{i_1,i_2}$。题目可以看成求

$$\s1\s2\s3\s4\s5\s6a_{i_1,i_2,i_3,i_4,i_5,i_6}$$

所以可以用六维前缀和。

直接写容斥容易写错，所以预处理的时候可以对每一维依次进行前缀和。处理询问的时候可以分别枚举每一维使用 $r$ 还是 $l-1$，符号为 $l-1$ 的维度个数。

:::info[代码]

[AC 记录](https://atcoder.jp/contests/abc465/submissions/77203633)

``` cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
ll n, a[11][11][11][11][11][11], q;
void solve()
{
	cin >> n;
	while (n--)
	{
		char c[6];
		ll v;
		for (ll i = 0; i < 6; i++)
		{
			cin >> c[i];
		}
		cin >> v;
		a[c[0] - '0' + 1][c[1] - '0' + 1][c[2] - '0' + 1][c[3] - '0' + 1][c[4] - '0' + 1][c[5] - '0' + 1] = v;
	}
	for (ll i0 = 1; i0 < 11; i0++)
	{
		for (ll i1 = 1; i1 < 11; i1++)
		{
			for (ll i2 = 1; i2 < 11; i2++)
			{
				for (ll i3 = 1; i3 < 11; i3++)
				{
					for (ll i4 = 1; i4 < 11; i4++)
					{
						for (ll i5 = 1; i5 < 11; i5++)
						{
							a[i0][i1][i2][i3][i4][i5] += a[i0 - 1][i1][i2][i3][i4][i5];
						}
					}
				}
			}
		}
	}
	for (ll i0 = 1; i0 < 11; i0++)
	{
		for (ll i1 = 1; i1 < 11; i1++)
		{
			for (ll i2 = 1; i2 < 11; i2++)
			{
				for (ll i3 = 1; i3 < 11; i3++)
				{
					for (ll i4 = 1; i4 < 11; i4++)
					{
						for (ll i5 = 1; i5 < 11; i5++)
						{
							a[i0][i1][i2][i3][i4][i5] += a[i0][i1 - 1][i2][i3][i4][i5];
						}
					}
				}
			}
		}
	}
	for (ll i0 = 1; i0 < 11; i0++)
	{
		for (ll i1 = 1; i1 < 11; i1++)
		{
			for (ll i2 = 1; i2 < 11; i2++)
			{
				for (ll i3 = 1; i3 < 11; i3++)
				{
					for (ll i4 = 1; i4 < 11; i4++)
					{
						for (ll i5 = 1; i5 < 11; i5++)
						{
							a[i0][i1][i2][i3][i4][i5] += a[i0][i1][i2 - 1][i3][i4][i5];
						}
					}
				}
			}
		}
	}
	for (ll i0 = 1; i0 < 11; i0++)
	{
		for (ll i1 = 1; i1 < 11; i1++)
		{
			for (ll i2 = 1; i2 < 11; i2++)
			{
				for (ll i3 = 1; i3 < 11; i3++)
				{
					for (ll i4 = 1; i4 < 11; i4++)
					{
						for (ll i5 = 1; i5 < 11; i5++)
						{
							a[i0][i1][i2][i3][i4][i5] += a[i0][i1][i2][i3 - 1][i4][i5];
						}
					}
				}
			}
		}
	}
	for (ll i0 = 1; i0 < 11; i0++)
	{
		for (ll i1 = 1; i1 < 11; i1++)
		{
			for (ll i2 = 1; i2 < 11; i2++)
			{
				for (ll i3 = 1; i3 < 11; i3++)
				{
					for (ll i4 = 1; i4 < 11; i4++)
					{
						for (ll i5 = 1; i5 < 11; i5++)
						{
							a[i0][i1][i2][i3][i4][i5] += a[i0][i1][i2][i3][i4 - 1][i5];
						}
					}
				}
			}
		}
	}
	for (ll i0 = 1; i0 < 11; i0++)
	{
		for (ll i1 = 1; i1 < 11; i1++)
		{
			for (ll i2 = 1; i2 < 11; i2++)
			{
				for (ll i3 = 1; i3 < 11; i3++)
				{
					for (ll i4 = 1; i4 < 11; i4++)
					{
						for (ll i5 = 1; i5 < 11; i5++)
						{
							a[i0][i1][i2][i3][i4][i5] += a[i0][i1][i2][i3][i4][i5 - 1];
						}
					}
				}
			}
		}
	}
	cin >> q;
	while (q--)
	{
		char l[6], r[6];
		for (ll i = 0; i < 6; i++)
		{
			cin >> l[i];
		}
		for (ll i = 0; i < 6; i++)
		{
			cin >> r[i];
		}
		bool flag = false;
		for (ll i = 0; i < 6; i++)
		{
			if (l[i] > r[i])
			{
				flag = true;
				cout << "0\n";
				break;
			}
		}
		if (flag)
		{
			continue;
		}
		ll ans = 0;
		for (ll t = 0; t < (1 << 6); t++)
		{
			ll idx[6], flag = 1;
			for (ll k = 0; k < 6; k++)
			{
				if (t & (1 << k))
				{
					idx[k] = l[k] - '0';
					flag *= -1;
				}
				else
				{
					idx[k] = r[k] - '0' + 1;
				}
			}
			ans += a[idx[0]][idx[1]][idx[2]][idx[3]][idx[4]][idx[5]] * flag;
		}
		cout << ans << '\n';
	}
}
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cout.tie(nullptr);
	ll t = 1;
	// cin >> t;
	while (t--)
	{
		solve();
	}
	return 0;
}
```

:::

---

### 题解 16：题解：AT_abc465_f [ABC465F] Sjeltzer?

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-07-07 13:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/w532luj6

~~似乎是很水的 F 题？~~

如果你写过二维数点，你肯定会 $O(q\log n)$ 做法和 $O(V^2+q)$ 的做法。前者可以离线扫描线，而后者可以使用**二维前缀和**。

本题就是六维数点。尚不确定 $O(q\log^5n)$ 或 $O(qn^{\frac 56})$ 做法能否通过。但是我们知道，$k$ 维数点除了 CDQ 和 KDT 之外，还能用上面对高维前缀和做法做到 $O(V^k+q)$。

本题 $V=10,k=6$，显然可过。

对于求解答案，显然可以使用[容斥](https://oiwiki.org/math/combinatorics/inclusion-exclusion-principle/#%E5%BC%95%E5%85%A5)解决。

特判上下界之间点数为 $0$ 的情况。

:::success[代码有点长]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int maxn=3e5+10;
int pre[10][10][10][10][10][10];
signed main() 
{
    int n;
    cin>>n;
    for(int i=1;i<=n;i++){
        char a,b,c,d,e,f;
        cin>>a>>b>>c>>d>>e>>f;
        a-='0',b-='0',c-='0',d-='0',e-='0',f-='0';
        int v;
        cin>>v;
        pre[a][b][c][d][e][f]+=v;
    }
    for(int a=1;a<10;a++){
        for(int b=0;b<10;b++){
            for(int c=0;c<10;c++){
                for(int d=0;d<10;d++){
                    for(int e=0;e<10;e++){
                        for(int f=0;f<10;f++){
                            pre[a][b][c][d][e][f]+=pre[a-1][b][c][d][e][f];
                        }
                    }
                }
            }
        }
    }
    for(int a=0;a<10;a++){
        for(int b=1;b<10;b++){
            for(int c=0;c<10;c++){
                for(int d=0;d<10;d++){
                    for(int e=0;e<10;e++){
                        for(int f=0;f<10;f++){
                            pre[a][b][c][d][e][f]+=pre[a][b-1][c][d][e][f];
                        }
                    }
                }
            }
        }
    }
    for(int a=0;a<10;a++){
        for(int b=0;b<10;b++){
            for(int c=1;c<10;c++){
                for(int d=0;d<10;d++){
                    for(int e=0;e<10;e++){
                        for(int f=0;f<10;f++){
                            pre[a][b][c][d][e][f]+=pre[a][b][c-1][d][e][f];
                        }
                    }
                }
            }
        }
    }
    for(int a=0;a<10;a++){
        for(int b=0;b<10;b++){
            for(int c=0;c<10;c++){
                for(int d=1;d<10;d++){
                    for(int e=0;e<10;e++){
                        for(int f=0;f<10;f++){
                            pre[a][b][c][d][e][f]+=pre[a][b][c][d-1][e][f];
                        }
                    }
                }
            }
        }
    }
    for(int a=0;a<10;a++){
        for(int b=0;b<10;b++){
            for(int c=0;c<10;c++){
                for(int d=0;d<10;d++){
                    for(int e=1;e<10;e++){
                        for(int f=0;f<10;f++){
                            pre[a][b][c][d][e][f]+=pre[a][b][c][d][e-1][f];
                        }
                    }
                }
            }
        }
    }
    for(int a=0;a<10;a++){
        for(int b=0;b<10;b++){
            for(int c=0;c<10;c++){
                for(int d=0;d<10;d++){
                    for(int e=0;e<10;e++){
                        for(int f=1;f<10;f++){
                            pre[a][b][c][d][e][f]+=pre[a][b][c][d][e][f-1];
                        }
                    }
                }
            }
        }
    }
    int q;
    cin>>q;
    while(q--){
        string x,y;
        cin>>x>>y;
        int ans=0;
        int xx[6],yy[6];
        for(int i=0;i<6;i++)xx[i]=x[i]-'0';
        for(int i=0;i<6;i++)yy[i]=y[i]-'0';
        bool no=0;
        for(int i=0;i<6;i++)no|=xx[i]>yy[i];
        if(no){//特判
            cout<<0<<endl;
            continue;
        }
        for(int i=0;i<(1<<6);i++){
            int z[6];//当前集合
            bool ok=1;
            for(int j=0;j<6;j++){
                if(i&(1<<j))z[j]=xx[j]-1;//相当于“不选”
                else z[j]=yy[j];//相当于“选”
                ok&=z[j]>=0;
            }
            if(!ok)continue;
            ans+=(__builtin_popcount(i)%2?-1:1)*(pre[z[0]][z[1]][z[2]][z[3]][z[4]][z[5]]);//(-1)^(|S|-|T|)
        }
        cout<<ans<<endl;
    }
    return 0;
}

```
:::

---

### 题解 17：题解：AT_abc465_f [ABC465F] Sjeltzer?

- 作者：_Lerche_（UID 1448462）
- 发布时间：2026-07-07 07:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fip60jgf

woc，我彻底怒了，在我赛后意识到这个题 $O(2^6q)$ 也能过而不是只有 $O(6q)$ 能过的时候，我的排名已经不知道飞到哪里去了。

首先只有 $y$ 的限制就是一个简单的高维前缀和，可以 $O(V)$ 求出来。

对于 $x$ 的限制，我们要求每一位都满足，这是困难的，直接用高维前缀和作差求出来的是至少满足一个条件的数字之和。

注意到数字串的长度为 $6$ 非常小，考虑容斥，设 $g_i$ 表示恰好有 $i$ 位不满足条件的数字之和，$f_i$ 表示至少有 $i$ 位不满足条件的数字之和，有：

$$f_i=\sum_{j=i}^6 \binom{j}{i}g_j$$

这是非常经典的二项式反演形式。

$$g_i=\sum_{j=i}^n(-1)^{j-i}\binom{j}{i}f_j$$

答案即为 $g_0$。具体实现上，完全不需要计算 $f,g$，直接枚举每一位限制的集合 $S$，并钦定其中不合法的位置（记个数为 $t$），答案即为 $\sum(-1)^tw(S)$，其中 $w(S)$ 是满足集合 $S$ 所有限制的数之和。

时间复杂度为 $O(V+q2^k)$，其中 $k=6$。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N = 1e6 + 10;
int n, q, v, flag, cnt, tmp;
ll s[N], ans;
string t, tx, ty;
int getn(string s){
	int num = 0;
	for (int i = 0; i < 6; i++) {
		num = num * 10 + s[i] - '0';
	}
	return num;
}
int main() {
	cin >> n;
	for (int i = 1; i <= n; i++) {
		cin >> t >> v;
		s[getn(t)] += v;
	}
	int pw[10] = {1, 10, 100, 1000, 10000, 100000, 1000000};
	for (int i = 0; i <= 5; i++) {
		for (int j = 1; j <= 999999; j++) {
			if ((j / pw[i]) % 10) {
				s[j] += s[j - pw[i]];
			}
		}
	}
	cin >> q;
	while (q--) {
		cin >> tx >> ty;
		flag = 0, ans = 0;
		for (int i = 0; i <= 5; i++) {
			if (tx[i] > ty[i]) flag = 1; 
		}
		if (flag) cout << "0" << '\n';
		else {
			for (int S = 0; S < (1 << 6); S++) {
				tmp = 0, cnt = 1, flag = 0;
				for (int i = 0; i <= 5; i++) {
					if ((S >> i) & 1) {
						if (tx[i] == '0') flag = 1;
						else {
							tmp += (tx[i] - '0' - 1) * pw[5 - i];
							cnt *= -1;
						}
					} else {
						tmp += (ty[i] - '0') * pw[5 - i];
					}
				}
				if (!flag) {
					ans += cnt * s[tmp];
				}
			}
			cout << ans << '\n';
		}
	}
	return 0;
}
```

---

### 题解 18：题解：【ABC465】F - Sjeltzer?

- 作者：Jason_wzc（UID 1639813）
- 发布时间：2026-07-05 10:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rxzbab1y

# 题解：ABC465 - F

题面：[Sjeltzer](https://atcoder.jp/contests/abc465/tasks/abc465_f)。

## 解题思路

题面中说 $|S_i| = 6$，这也就意味着所有不同的 $S_i$ 的数量仅为 $10^6$，因此可以把所有 $S_i$ 建成节点。不过单次查询的复杂度需要优化到 $O(1) \sim O(\log N)$。

首先想单次 $O(\log N)$ 的做法。这种复杂度一般是**二分、倍增或者某种二进制优化**，这几种方法在这道题中都不可行。

再考虑 $O(1)$。模拟一下可以发现，满足 $x_k \leq s_k \leq y_k$ 的 $s$ 在以每个 $s_k$ 为第 $k$ 维的每一维上都具有连续性，由此不难想到用**六维前缀和**。

### 六维前缀和的构建

因为每一维的取值为 $0 \sim 9$，因此可以直接用一个六位数作为前缀和数组的下标。

构建时，遍历 $000000 \sim 999999$，若当前项的当前位不是 $0$，则更新前缀和数组 $a_i = a_i + a_{i - cur}$，其中 $cur$ 是遍历的每一维（即 $10^{0 \sim 5}$）。

### 答案查询

很直观的是，如果有任意 $x_k > y_k$，直接输出 $0$。

其它情况下，答案就在六维前缀和的 $2^6 = 64$ 个角落点上进行加减操作，具体地：

1. 外层枚举 $0 \sim 63$，表示每一个角落点；

2. 计算角落点在十进制表示中的索引 $s$；

3. （找规律或用容斥原理得）若当前有奇数个下界，则 $ans = ans - a_s$，否则 $ans = ans + a_s$。

## 代码实现

```cpp line-numbers
#include <iostream>
#include <vector>
#include <algorithm>
#include <climits>
#include <atcoder/all>
#define endl '\n'
using namespace std;
typedef long long ll;

int main(int argc, char* argv[]) {
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr); cout.tie(nullptr);

    int n;
    cin >> n;
    vector<ll> a(int(1e6), 0);
    for (int i = 0; i < n; i++) {
        int s, v;
        cin >> s >> v;
        a[s] = v;
    }
    // 构建前缀和
    array<int, 6> pre = { 100000, 10000, 1000, 100, 10, 1 };
    for (auto& cur : pre) {
        for (int i = 0; i < int(1e6); i++) {
            if ((i / cur) % 10 > 0) {
                a[i] += a[i - cur];
            }
        }
    }
    int times;
    cin >> times;
    while (times--) {
        string xs, ys;
        cin >> xs >> ys;
        array<int, 6> xd, yd;
        bool fg = false;
        for (int i = 0; i < 6; i++) {
            xd[i] = xs[i] - '0';
            yd[i] = ys[i] - '0';
            fg |= (xd[i] > yd[i]);
        }
        if (fg) {
            cout << 0 << endl;
            continue;
        }
        // 查询答案
        ll ans = 0;
        for (int msk = 0; msk < 64; msk++) {
            int s = 0; // 在前缀和数组中的索引
            bool fg = false;
            for (int k = 0; k < 6; k++) {
                int d = (msk & (1 << k) ? xd[k] - 1 : yd[k]); // 判断角落点在当前维是上界还是下界
                if (d < 0) { // 注意 xd[k] == 0 的情况
                    fg = true;
                    break;
                }
                (s *= 10) += d;
            }
            if (fg) { // 跳过无效的角落点
                continue;
            }
            ans += (__builtin_popcount(msk) & 1 ? -a[s] : a[s]);
        }
        cout << ans << endl;
    }
    return 0;
}
```

---

