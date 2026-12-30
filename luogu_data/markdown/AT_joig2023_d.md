# AT_joig2023_d コイン集め 2 (Coin Collecting 2)

- 难度：提高+/省选−（difficulty=4）
- 标签：博弈论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joig2023_d

## 题目描述

在桌子上，按纵向 $H$ 行、横向 $W$ 列排放着若干个矩形排列的硬币。最初，从上到下第 $i$ 行（$1 \leq i \leq H$），从左到右第 $j$ 列（$1 \leq j \leq W$）的硬币，如果 $S_{i,j}=$ `#`，则为正面朝上；如果 $S_{i,j}=$ `.`，则为反面朝上。

葵和凛决定用这些硬币玩一个游戏。游戏流程如下：

1. 葵选择任意一行，将该行所有硬币全部翻面。
2. 凛选择任意一列，将该列所有硬币全部翻面。
3. 最后，葵获得所有正面朝上的硬币，凛获得所有反面朝上的硬币。

葵与凛都会尽可能多地获得硬币。

给定游戏开始时所有硬币的状态，请编写程序求出二人在均采取最优策略情况下，各自能获得多少硬币。

## 输入格式

输入格式如下：

> $H$ $W$  
> $S_{1,1}$ $S_{1,2}$ $\cdots$ $S_{1,W}$  
> $S_{2,1}$ $S_{2,2}$ $\cdots$ $S_{2,W}$  
> $\vdots$  
> $S_{H,1}$ $S_{H,2}$ $\cdots$ $S_{H,W}$

## 输出格式

请按顺序输出葵和凛各自的得分，用空格分隔。

## 样例

### 样例输入 #1

```text
1 1
#
```

### 样例输出 #1

```text
1 0
```

### 样例输入 #2

```text
5 5
#####
####.
###..
##...
#....
```

### 样例输出 #2

```text
13 12
```

### 样例输入 #3

```text
1 40
..........##########..........##########
```

### 样例输出 #3

```text
19 21
```

### 样例输入 #4

```text
7 1
#
#
#
#
#
#
#
```

### 样例输出 #4

```text
1 6
```

### 样例输入 #5

```text
5 5
.###.
...##
..##.
.##..
##...
```

### 样例输出 #5

```text
11 14
```

### 样例输入 #6

```text
10 40
........................................
..######.....####.....#####.....####....
.....#......#....#......#......#........
.....#......#....#......#......#........
.....#......#....#......#......#........
.....#......#....#......#......#..####..
..#..#......#....#......#......#....#...
..#..#......#....#......#......#....#...
...##........####.....#####.....####....
........................................
```

### 样例输出 #6

```text
104 296
```

## 提示

## 子任务

1. （$2$ 分）$H=1$, $W=1$。
2. （$8$ 分）$H=1$, $W \leq 40$。
3. （$9$ 分）$H \leq 40$, $W=1$。
4. （$14$ 分）$H=2$, $W=2$。
5. （$23$ 分）$H \leq 40$, $W \leq 40$。
6. （$18$ 分）$H \leq 250$, $W \leq 250$。
7. （$26$ 分）无额外限制。

## 样例解释 1

对于该输入，无论怎样游戏都必然如下进行：

1. 首先，葵将第 $1$ 行的所有硬币翻面。
2. 接着，凛将第 $1$ 列的所有硬币翻面。

此时，唯一的硬币面朝现状为“正→反→正”，因此葵能获得 $1$ 枚硬币，凛无法获得硬币。因此，按顺序输出 $1$、$0$，中间用空格分隔。

此外，该输入满足子任务 $1, 2, 3, 5, 6, 7$ 的限制。

## 样例解释 2

两人均采用最优策略时，游戏过程的一种示例如下图：

![ ](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_joig2023_d/577e9b9ffba583470d61b7d45021c7301a00e64028a75ab5e5a2b3b1ff1f6859.png)

该输入满足子任务 $5, 6, 7$ 的限制。

## 样例解释 3

该输入满足子任务 $2, 5, 6, 7$ 的限制。

## 样例解释 4

该输入满足子任务 $3, 5, 6, 7$ 的限制。

## 样例解释 5

该输入满足子任务 $5, 6, 7$ 的限制。

## 样例解释 6

该输入满足子任务 $5, 6, 7$ 的限制。

## 数据范围

- $H \geq 1$。
- $W \geq 1$。
- $H \times W \leq 500\,000$。
- $S_{i,j}$ 为 `#` 或 `.`，其中 $1 \leq i \leq H$，$1 \leq j \leq W$。
- $H,W$ 为整数。

由 ChatGPT 5 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：AT_joig2023_d コイン集め 2 (Coin Collecting 2) 题解

- 作者：Lin_Yi_Rui（UID 1126422）
- 发布时间：2026-10-04 20:16
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/zfqth3ay

## 分析
当先手操作后，后手肯定选择正面朝上最多的一列翻转。     
那么先手操作固定时，后手操作及得分也是固定的。

## 做法
枚举先手翻转的行，然后可以分别计算出两人的得分情况。            

因为先手会预判后手的最优回应，并选择使自己最终得分最大的行，所以答案应该是先手得分最大的方案。

## 复杂度
$O(h)$ 枚举被翻转的行，$O(w)$ 暴力计算后手的得分。

所以时间复杂度总是 $O(hw)$。

---

### 题解 2：题解：AT_joig2023_d コイン集め 2 (Coin Collecting 2)

- 作者：zhoujq123456（UID 1421577）
- 发布时间：2026-10-04 20:38
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ueumpolw

## 题面分析
  甲先选择一行翻转，乙再翻转一列，那么不仿给甲甲预知未来的能力，则枚举甲，那么乙一定会选择正面最多的那一列翻转，那么反转后就可以获得更多的反面，理清思路，枚举甲，让乙选正面最多的那一列翻转，最后在所有情况中选甲得分最多的一种（甲预知未来），即可得到最终代码。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m;
vector<bool> a[500005];
struct no{
	int w,b;
}l[500005],h[500005];
int ansb,answ;
vector<bool> t[500005];
void fun(int x,int y){
	if(a[x][y]){
		l[y].b++;
		h[x].b++;
		ansb++;
	}
	else{
		l[y].w++;
		h[x].w++;
		answ++;
	}
}
int main(){
	ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;++i){
		string s;
		cin>>s;
		a[i].push_back(0);
		for(int j=0;j<m;++j){
			if(s[j]=='#'){
				a[i].push_back(1);
			}
			else{
				a[i].push_back(0);
			}
			fun(i,j+1);
		}
	}
	if(n==1){//特判部分分
		int t;
		t=ansb;
		ansb=answ;
		answ=t;
		if(ansb!=0){
			ansb--;
			answ++;
		}
		else{
			answ--;
			ansb++;
		}
		cout<<ansb<<" "<<answ;
	}
	else if(m==1){
		if(ansb!=0){
			ansb--;
			answ++;
		}
		else{
			answ--;
			ansb++;
		}
		int t;
		t=ansb;
		ansb=answ;
		answ=t;
		cout<<ansb<<" "<<answ;
	}
	else{
		int maxb=0,maxw=0;
		for(int i=1;i<=n;++i){
			int tb=ansb+h[i].w-h[i].b,tw=answ+h[i].b-h[i].w;
			int maxx=0;
			for(int j=1;j<=m;++j){
				int sumb=0,sumw=0;
				if(a[i][j]){
					sumb=l[j].b-1,sumw=l[j].w+1;
				}
				else{
					sumb=l[j].b+1,sumw=l[j].w-1;
				}
				maxx=max(maxx,sumb);
			}
			tb=tb-maxx+n-maxx,tw=tw+maxx-n+maxx;
			if(maxb<tb){
				maxb=tb,maxw=tw;
			}
		}
		cout<<maxb<<" "<<maxw;
	}
	return 0;
}
```
## 后记
模拟赛中唯一对的一题（QwQ）悲

---

### 题解 3：AT_joig2023_d コイン集め 2 (Coin Collecting 2)题解

- 作者：winter_forever（UID 1127386）
- 发布时间：2026-10-04 20:58
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/p9i8ov4r

### 题目大意：

题面已经够简洁了，这里就不再做叙述了。

### 分析：

存储的话用动态数组就行。

假如说第一个人已经操作完成，那么第二个人的操作方案是唯一的，即操作一列，使得这一列上正面朝上的硬币数减去反面朝上的硬币数的数量最大。

对于第一个人的操作，这显然是不容易确定的，所以可以枚举第一个人操作了第 $i$ 行，然后由上面我们已经推出的结论，可以直接通过计算得出当前情况下第二个人会改动第几列。然后对于第一个人的每一种操作情况，计算第二个人操作完成之后第一个人的收益，取最大的哪一种情况即可，因为第一个人选取的时候也是根据最优策略选择的，他肯定想要在所有操作完成之后得到最大的收益。

枚举第一个人的操作方案是 $O(n)$ 的，计算第二个人当前情况下的选择是 $O(m)$ 的，时间复杂度是 $O(nm)$，可过。

### 代码

```cpp
#include<iostream>
#include<cstdio>
#include<vector>
#define int long long
using namespace std;
inline int read(){int f=1,x=0;char ch=getchar();while(ch<'0'||ch>'9'){if(ch=='-') f=-1;ch=getchar();}while(ch>='0'&&ch<='9'){x=(x<<1)+(x<<3)+(ch^48);ch=getchar();}return f*x;}
inline void write(int x){if(x<0){putchar('-');x=-x;}if(x>9) write(x/10);putchar(x%10+'0');}
const int N=6e5+5;
int n,m,x,cnt[5],cnth[N],cntl[N];
vector<int> v[N];
char s;
signed main(){
	n=read(),m=read();
	for(int i=1;i<=n;++i){
		v[i].push_back(-1);
		for(int j=1;j<=m;++j){
			cin>>s;
			x=(s=='#'?1:0);
			v[i].push_back(x);
			cnth[i]+=x,cntl[j]+=x;
			cnt[x]++;
		}
	}
	int idx=1,idy=1,maxx2=-2e16;
	for(int i=1;i<=n;++i){
		int res=0;
		for(int j=1;j<=m;++j){
			if(v[i][j]==1){
				res--;
				cnt[v[i][j]]--;
				cnth[i]--;
				cntl[j]--;
				v[i][j]^=1;
				cnt[v[i][j]]++;
			}else{
				res++;
				cnt[v[i][j]]--;
				v[i][j]^=1;
				cnt[v[i][j]]++;
				cnth[i]++;
				cntl[j]++;
			}
		}
		int tmp=res,maxx=0,id=1;
		for(int j=1;j<=m;++j){
			if(maxx<cntl[j]) maxx=cntl[j],id=j;
		}
		tmp+=(n-maxx)-maxx;
		if(tmp>maxx2) maxx2=tmp,idx=i,idy=id;
		for(int j=1;j<=m;++j){
			if(v[i][j]==1){
				cnt[v[i][j]]--;
				cnth[i]--;
				cntl[j]--;
				v[i][j]^=1;
				cnt[v[i][j]]++;
			}else{
				cnt[v[i][j]]--;
				v[i][j]^=1;
				cnt[v[i][j]]++;
				cnth[i]++;
				cntl[j]++;
			}
		}
	}
	for(int j=1;j<=m;++j){
		if(v[idx][j]==1){
			cnt[v[idx][j]]--;
			cnth[idx]--;
			cntl[j]--;
			v[idx][j]^=1;
			cnt[v[idx][j]]++;
		}else{
			cnt[v[idx][j]]--;
			v[idx][j]^=1;
			cnt[v[idx][j]]++;
			cnth[idx]++;
			cntl[j]++;
		}
	}
	for(int i=1;i<=n;++i){
		cnt[v[i][idy]]--; 
		cnt[v[i][idy]^1]++;
	}
	write(cnt[1]);
	putchar(' ');
	write(cnt[0]);
	return 0;
}
```

---

### 题解 4：题解：AT_joig2023_d コイン集め 2 (Coin Collecting 2)

- 作者：xjsmsms（UID 723205）
- 发布时间：2026-10-04 17:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/p2hllyd6

发现一个小众宝藏题。

我们称 $\texttt{'.'}$ 为 $0$，$\texttt{'\#'}$ 为 $1$。

首先对于 $A$ 的策略直接选择贪心显然不对，因为 $A$ 不仅要考虑选择一个贡献最大一行，还要考虑消减 $B$ 选择的列对于 $1$ 的代价。这个贪心的反例应该很好构造。

```
. . #
# # .
# # .
# # .
```
这个反例中 $A$ 会翻转第一行，然后你会发现这个时候 $B$ 会翻转第 $3$ 列。这个方案的黑点数量不是最多的。


所以我们考虑枚举 $A$ 翻转的哪一行，然后求出来对白点贡献最多的一列让 $B$ 选择，进行翻转。取出最大的答案。直接暴力做是 $O(nm^2)$ 的。考虑优化，我们发现翻转一行，对每一列的影响都是 $O(1)$ 的，所以预处理出每一列的和，然后扫一遍所有列取出来贡献最大的那个值就行。时间复杂度是 $O(nm)$ 的。

```cpp
#include <bits/stdc++.h>
#define ll long long 
#define rep(i,a,n) for(int i = (a);i<=(n);++i)
#define endl '\n'

using namespace std;

template<typename T>inline void read(T &x){
	char c = getchar();
	short int t = 1;x = 0;
	for(;!isdigit(c);c = getchar())if(c == '-')t=-1;
	for(;isdigit(c);c = getchar())x = (x<<1) + (x<<3) + (c^48);
	x*=t;
}
const int N = 5e5 + 10;

vector<int> vec[N];
int n = 0,m = 0;
ll sum[N];
char c[N];

signed main(){
//	freopen("coin.in","r",stdin);
//	freopen("coin.out","w",stdout);
	read(n);read(m);
	ll S = 0;
	rep(i,1,n){
		scanf(" %s",c+1);
		vec[i].assign(m+5,0);
		
		rep(j,1,m){
			if(c[j] == '1'){
				vec[i][j] = 1;
				S++;
			}
			else{
				vec[i][j] = 0;
			}
		}
	}
	
	rep(j,1,m){
		rep(i,1,n){
			sum[j] += (vec[i][j] == 0);
		}
	}
	
	ll max1 = 0,max2 = 0;	
	for(int i = 1;i<=n;++i){
		ll cnt = 2e9;
		ll res = S;
		for(int j = 1;j<=m;++j){
			if(vec[i][j] == 1){
				res--;
				sum[j]++;
			}else{
				res++;
				sum[j]--;
			}
		}
		
		for(int j = 1;j<=m;++j){
			cnt = min(cnt,sum[j]); // 选一列白点数量最少的反转。
		}
		res -= (n - cnt);
		res += cnt;
//		cout <<"res & t : "<<res<<" "<<t<<endl;
		if(res >= max1){
			max1 = res;
			max2 = n*m - max1;
		}
		
		for(int j = 1;j<=m;++j){
			if(vec[i][j] == 1){
				sum[j]--;
			}else{
				sum[j]++;
			}
		}
	}
	cout <<max1<<" "<<max2<<endl;
	
	
	
	return 0;
}
/*
首先考虑一个贪心，将黑色看作 1，白色看作 -1，A 就取和最大的一行进行修改，B 就取和最小的一列进行修改。

那么你考虑这个东西的后效性是什么，修改完一行后，会对 所有列产生一个 +1 或者 -1 的贡献。

会导致有可能 B 的选择发生变化？如果 B 的选择从一开始的第 x 列变成了第 y 列，那么选择这个第 y 列

也是当前局面的最优解。所以直接贪心并不一定对的，有可能会有一些 A 按照当前局面最优解来，但是修改完之后

让原来的一列上黑子变得最多的一列了，这个时候 B 修改这一列会对  A 产生更多的贡献。

而 A 一开始选择消掉那一列上的一个黑子，才能取得最大的价值。

2 3
100
011
*/
```

代码是模拟赛的赛时代码，模拟赛题面输入和原题不太一样。

---

### 题解 5：题解：AT_joig2023_d コイン集め 2 (Coin Collecting 2)

- 作者：couil（UID 1753157）
- 发布时间：2026-10-05 20:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7mntcqn8

# [AT_joig2023_d](https://www.luogu.com.cn/problem/AT_joig2023_d) 题解

## [原题网址](https://atcoder.jp/contests/joig2023-open/tasks/joig2023_d)

## 思路分析

### 基础思路

思路比较简单，暴力枚举葵选择反转哪一行，而我们可以易得凛在葵进行操作后一定有一种最优的操作使其在翻转某一列得到的硬币最多。

### 计算方法

每次都在葵操作后重新计算每一列会 TLE，所以输入时预处理每一列反面朝上的硬币数量，在葵操作后加或减一即可（因为葵反转的是一行，平均分配到每一列就是翻转了一枚硬币）。

## 代码实现

### 输入方法

我们并不知道 $H$ 和 $W$ 的具体限制，如果使用 vector 的话会比较麻烦，这里给出一种二维压一位的思路。因为 $H \times W \le 5 \times 10 ^ 5$，所以我们可以直接定义一个长度为 $5 \times 10 ^ 5$ 的一维数组。在输入中每一行有 $W$ 个元素，所以每个元素的位置可以被表示为 $($ 在这个元素之前的所有完整行数 $ \times W +$ 该元素在当前行的位置 $)$。

### 实现思路

输入后直接枚举葵的操作，同时枚举求出凛的操作后进行统计，对答案求最大值即可（因为我们枚举的是葵的操作，凛每次的最优操作已经求出来了），时间复杂度 $O(HW)$。

### [AC](https://atcoder.jp/contests/joig2023-open/submissions/79799116) 代码

```cpp
#include <iostream>
#include <cstdio>
using namespace std;
const int MAXN = 5e5 + 5;
int h, w, m, adj[MAXN], b[MAXN];
string s;
int solve(int x)
{
	int res = m; // 统计正面朝上的硬币个数，初始时为m个 
	int ls = -1, wz = 0; // 判断翻转哪一列最优 
	for(int i = 1; i <= w; i++) // 先统计葵翻转第x行所造成的数量影响，顺便计算凛的最优解 
	{
		if(adj[(x - 1) * w + i]) // 如果这一枚硬币是正面朝上 
		{
			res--; // 翻转后反面朝上 
			if(ls < b[i] - 1) // 如果翻转这一列是更优的（-1代表有一个硬币因为葵的操作变成反面朝上了） 
			{
				ls = b[i] - 1; // 更新数量和位置 
				wz = i;
			}
		}
		else // 如果这一枚硬币是反面朝上 
		{
			res++; // 翻转后正面面朝上
			if(ls < b[i] + 1)
			{
				ls = b[i] + 1;
				wz = i;
			} // 更新同上 
		}
	} 
	return res + ((h - ls) - ls); // 注意res统计的是正面朝上的硬币个数
}
int main()
{
	cin >> h >> w;
	for(int i = 1; i <= h; i++)
	{
		cin >> s;
		for(int j = 1; j <= w; j++)
		{
			adj[(i - 1) * w + j] = (s[j - 1] == '#'); // 二维压一维 
			b[j] += (s[j - 1] == '#'); // 每一列正初始时为面的硬币个数统计 
			m += (s[j - 1] == '#'); // 总共有多少个初始时为正面的硬币 
		}
	}
	int ans = 0;
	for(int i = 1; i <= h; i++) // 枚举葵翻转每一行 
	{
		ans = max(ans, solve(i));
	}
	printf("%d %d", ans, h * w - ans); // 输出答案 
	return 0;
}
```

*The End.*

---

