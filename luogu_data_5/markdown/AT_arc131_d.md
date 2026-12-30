# AT_arc131_d [ARC131D] AtArcher

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc131_d

## 题目描述

りんごさん参加了射箭比赛“AtArcher”。

在 AtArcher 中，选手要在数轴上的靶子上射出 $N$ 支箭，以比拼总得分。靶子的中心位于坐标 $0$，根据箭命中的位置，得分规则如下：

- 对于 $i = 0, 1, \dots, M-1$，如果箭命中的位置距离中心在 $r_i$ 到 $r_{i+1}$ 之间，则获得 $s_i$ 分；如果距离大于 $r_M$，则得分为 $0$。**如果正好命中边界，则按较高分数计算。**
- 距离中心越近，得分越高。即满足以下条件：
  - $0 = r_0 < r_1 < \cdots < r_{M-1} < r_M$
  - $s_0 > s_1 > \cdots > s_{M-1} > 0$

例如，当 $r = (0, 2, 7, 9),\ s = (100, 70, 30)$ 时，得分如下图所示。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_arc131_d/87bb83172b692d63b862011e8b84e6414b495125.png)

此外，AtArcher 还有一条特殊规则：“任意两支箭之间的距离必须至少为 $D$。”如果违反此规则，则会被判定为失格，总得分为 $0$。

现在，已知りんごさん已经射完所有的箭，请问她最多能获得多少分？

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $M$ $D$ $r_0$ $r_1$ $\cdots$ $r_{M-1}$ $r_M$ $s_0$ $s_1$ $\cdots$ $s_{M-1}$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
3 3 3
0 2 7 9
100 70 30
```

### 样例输出 #1

```text
270
```

### 样例输入 #2

```text
3 3 8
0 2 7 9
100 70 30
```

### 样例输出 #2

```text
200
```

### 样例输入 #3

```text
7 5 47
0 10 40 100 160 220
50 25 9 6 3
```

### 样例输出 #3

```text
111
```

### 样例输入 #4

```text
100 1 5
0 7
100000000000
```

### 样例输出 #4

```text
300000000000
```

### 样例输入 #5

```text
15 10 85
0 122 244 366 488 610 732 854 976 1098 1220
10 9 8 7 6 5 4 3 2 1
```

### 样例输出 #5

```text
119
```

## 提示

### 限制条件

- $1 \leq N \leq 10^5$
- $1 \leq M \leq 10^5$
- $1 \leq D \leq 10^6$
- $0 = r_0 < r_1 < \cdots < r_{M-1} < r_M \leq 10^{11}$
- $10^{11} \geq s_0 > s_1 > \cdots > s_{M-1} > 0$
- 所有输入均为整数

### 样例解释 1

本样例对应题目中的例子，但 $D = 3$。例如，将 $N = 3$ 支箭分别射在坐标 $-6, -2, 1$，可以分别获得 $70, 100, 100$ 分。此时总得分为 $270$ 分，是可实现的最大得分。![](https://img.atcoder.jp/arc131/3b9fbfbeaf90d953098e650d7b070e0d.png) 需要注意，不能将所有箭都射入 $100$ 分区域获得 $300$ 分，因为任意两支箭之间必须至少间隔 $D = 3$，否则会被判定为失格，总得分为 $0$。

### 样例解释 2

本样例也对应题目中的例子，但 $D = 8$。例如，将 $N = 3$ 支箭分别射在坐标 $-7, 1, 9$，可以分别获得 $70, 100, 30$ 分。此时总得分为 $200$ 分，是可实现的最大得分。![](https://img.atcoder.jp/arc131/aefdd113cd212d29142783d0ffb1ea1e.png)

### 样例解释 3

例如，如下图所示射箭时，总得分为 $111$ 分，这是最大值。![](https://img.atcoder.jp/arc131/2058c9b1e1deeea3bc6bae11da70b210.png)

### 样例解释 4

虽然可以射 $N = 100$ 支箭，但为了不被判定为失格，在有得分的区域内最多只能放入 $3$ 支箭。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：[ARC131D] AtArcher 题解

- 作者：Phartial（UID 376161）
- 发布时间：2023-03-30 12:00
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/un7u9zk6

## 题意

数轴上有一个箭靶以 $0$ 为轴心左右对称，给定每个得分区域的范围和分值，要求射 $N$ 支箭在靶上，且任意两支箭的距离不少于 $D$，求最大得分。保证从中心向两侧分数不增。特别的，如果有一只箭射在了分界点上，以较大得分为准。

## 思路

结论一：最优方案中，每只箭必定射在整点上。

显然。

结论二：最优方案中，两只相邻箭之间的距离必定恰好为 $D$。

因为分数的单调性，我们可以把更靠外的那支箭往中心压，肯定不劣。

我们定义一支箭为中心箭当且仅当以其为中心将箭靶分成左右两半，左边箭的数量和右边箭的数量相差不超过 $1$。

结论三：最优方案中，最靠近中心的那支箭必定是中心箭。

若中心箭不最靠近中心，我们可以把箭较多的那一部分取一支箭射到另一边，由于分数的单调性，肯定不劣。

结论四：最优方案中，以 $0$ 为对称轴翻折，$[0,D)$ 中必定有一支箭，且其为中心箭。

显然。

于是考虑枚举靠右的中心箭的位置，那么 $<0$ 的部分有恰好 $\lfloor \dfrac{N}{2}\rfloor$ 支箭，$\ge 0$ 的部分有恰好 $\lceil\dfrac{N}{2}\rceil$ 支箭。知道中心箭的位置后，我们可以推出剩下 $N-1$ 支箭的位置，于是我们就得到了一个 $O(ND)$ 的解法。

考虑优化，可以发现，当我们把左半边和右半边分开考虑，那么分数的每一个分界点最多被跨越一次，换句话说，分数的变化次数最多为 $O(M)$ 次。于是考虑维护分界点与跨越事件，每次只更新被跨越的分界点，时间复杂度 $O(N+D+M)$。

```cpp
#include <iostream>
#include <vector>

using namespace std;
using LL = long long;

const int kM = 1e5 + 1, kD = 1e6 + 1;

int n, m, d;
LL r[kM], s[kM], ans, ns, sd[2][kD];
vector<int> l[kD];

void G(LL n, int o) {
  ns = 0;
  for (int i = 0, j = 0; i < n; ++i) {
    for (; j < m && 1LL * i * d > r[j + 1]; ++j) {
    }
    ns += s[j];
  }
  sd[o][0] = ns;
  for (int p = 1; p <= d; ++p) {
    for (int i : l[p - 1]) {
      if (r[i + 1] < p + (n - 1LL) * d) {
        ns += s[i + 1] - s[i];
      }
    }
    sd[o][p] = ns;
  }
}

int main() {
  ios_base::sync_with_stdio(0), cin.tie(0);
  cin >> n >> m >> d;
  for (int i = 0; i <= m; ++i) {
    cin >> r[i];
  }
  for (int i = 0; i < m; ++i) {
    cin >> s[i];
    l[r[i + 1] % d].push_back(i);
  }
  G(n / 2, 0), G((n + 1) / 2, 1);
  for (int i = 0; i < d; ++i) {
    ans = max(ans, sd[1][i] + sd[0][d - i]);
  }
  cout << ans;
  return 0;
}
```

---

### 题解 2：ARC131D 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-05-05 18:39
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9jjfup48

观察可以发现：

- 使每支箭的距离都为 $D$ 一定不劣；
- 每支箭坐标一定为整数；
- 设最左边的箭坐标为 $x$，那么 $x$ 太小时可以把最左边的箭移到最右边，$x$ 太大时可以把最右边的箭移到最左边。计算可得 $x$ 的最优取值范围为 $x \in [-\left\lfloor\frac{ND}{2}\right\rfloor, -\left\lfloor\frac{ND}{2}\right\rfloor + D)$。

这样枚举 $x$ 就得到了一个 $O(mD)$ 做法。

考虑与其单独算每个 $x$ 的得分，不如把所有 $x$ 放在一起考虑，单独算每个线段的贡献。预处理出 $(l_i, r_i, v_i)$ 表示坐标落在 $[l_i, r_i)$ 的箭能得 $v_i$ 分，对于一个固定的 $x$，差分可得坐标落在这个区间内的箭的数量为：

$$\max(\min(\left\lceil\frac{r_i - x}{D}\right\rceil, n), 0) - \max(\min(\left\lceil\frac{l_i - x}{D}\right\rceil, n), 0)$$

发现因为 $x$ 取值区间长度为 $D$，所以上面式子中左、右项的值最多变一次。二分出极长相同区间后，对这个范围的 $x$ 的答案区间加上面式子乘上 $v_i$，可以使用差分。

时间复杂度 $O(m \log D + D)$。

[code](https://atcoder.jp/contests/arc131/submissions/41186695)

---

### 题解 3：题解：AT_arc131_d [ARC131D] AtArcher

- 作者：thousands_of_years（UID 907667）
- 发布时间：2026-03-27 10:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/by0duc2c

宝宝题。
## solution
性质就俩：对称和单调性。

只考虑一边的话，直接跳 $d$ 的倍数。

现在是两边，那么就是两边进行合并即可。

你枚举左边的坐标 $x$，那么右边坐标就是 $d-x$。

分别都是直接跳倍数，这可以 $O(m)$（具体就是维护对 $d$ 取模相同的数组，值为 $\frac{len}{d} \times val$ 的全局加，还有个区间 $+val$ 操作，只需要知道最后的值，差分后前缀和即可）预处理得到，这就做完了。

---

### 题解 4：AT_arc131_d

- 作者：Sampson_YW（UID 190227）
- 发布时间：2023-11-30 17:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pt38zfg7

显然肯定是越靠近中心答案越优，且相邻两个球之间的间距肯定恰好等于 $D$。

将第 $\lfloor\frac{n}{2}\rfloor+1$ 个球放到 $x=0$ 原点上，然后将所有球一点一点向右平移。平移一定距离后会有些球的所在区域发生变化，且容易发现同一个区域交界处如果被不同的球经过了两次，那么答案肯定不优。因为可以将最右边的球放到最左边。

那么用个堆维护当前最小需要的位移量才会让某个球的所在区域变化，并记录一下是哪个球就行了。

[code](https://atcoder.jp/contests/arc131/submissions/48050892)

---

### 题解 5：题解：AT_arc131_d [ARC131D] AtArcher

- 作者：nbwnd（UID 722094）
- 发布时间：2026-03-27 11:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9b3j62q1

### solution 

考虑性质。

1. 相邻两只箭距离为 $D$ 一定不劣。
2. 左右两边箭的数量之差不超过 $1$。

这都是显然的。

我们利用这两个性质考虑这道题。

分成两个部分，先考虑 $>0$ 的部分。

显然我们由性质 $1$ 可以推出我们第一支箭的位置在 $[0,D)$ 的范围。

于是我们不难得到一个复杂度为 $O(ND)$ 的算法。

考虑优化，我们把所有数看作一个整体，每一个数如果要引起答案的变化就必须跨越边界，边界是我们容易处理的。

于是我们可以在 $O(N)$ 内得出最初的答案，在 $O(M)$ 内计算每一个答案的变化量。

这样我们就得到了一边的答案数，另外一边同理。

最后合并两边的答案即可。

### code

```cpp
#include<bits/stdc++.h>
//吹き込んだそよ風が
//窓辺の花を揺らして
//仰ぐ今日の空は
//あの時描いた青だった
namespace fast_IO {
#define IOSIZE 1000000
	char ibuf[IOSIZE], obuf[IOSIZE], *p1 = ibuf, *p2 = ibuf, *p3 = obuf;
#define getchar() ((p1==p2)and(p2=(p1=ibuf)+fread(ibuf,1,IOSIZE,stdin),p1==p2)?(EOF):(*p1++))
#define putchar(x) ((p3==obuf+IOSIZE)&&(fwrite(obuf,p3-obuf,1,stdout),p3=obuf),*p3++=x)
#define isdigit(ch) (ch>47&&ch<58)
#define isspace(ch) (ch<33)
	template<typename T> inline T read() { T s = 0; int w = 1; char ch; while (ch = getchar(), !isdigit(ch) and (ch != EOF)) if (ch == '-') w = -1; if (ch == EOF) return false; while (isdigit(ch)) s = s * 10 + ch - 48, ch = getchar(); return s * w; }
	template<typename T> inline bool read(T &s) { s = 0; int w = 1; char ch; while (ch = getchar(), !isdigit(ch) and (ch != EOF)) if (ch == '-') w = -1; if (ch == EOF) return false; while (isdigit(ch)) s = s * 10 + ch - 48, ch = getchar(); return s *= w, true; }
	template<typename T> inline void print(T x) { if (x < 0) putchar('-'), x = -x; if (x > 9) print(x / 10); putchar(x % 10 + 48); }
	inline bool read(char &s) { while (s = getchar(), isspace(s)); return true; }
	inline bool read(char *s) { char ch; while (ch = getchar(), isspace(ch)); if (ch == EOF) return false; while (!isspace(ch)) *s++ = ch, ch = getchar(); *s = '\000'; return true; }
	inline void print(char x) { putchar(x); }
	inline void print(char *x) { while (*x) putchar(*x++); }
	inline void print(const char *x) { for (int i = 0; x[i]; i++) putchar(x[i]); }
	inline bool read(std::string& s) { s = ""; char ch; while (ch = getchar(), isspace(ch)); if (ch == EOF) return false; while (!isspace(ch)) s += ch, ch = getchar(); return true; }
	inline void print(std::string x) { for (int i = 0, n = x.size(); i < n; i++) putchar(x[i]); }
	inline bool read(bool &b) { char ch; while(ch=getchar(), isspace(ch)); b=ch^48; return true; }
	inline void print(bool b) { putchar(b+48); }
	template<typename T, typename... T1> inline int read(T& a, T1&... other) { return read(a) + read(other...); }
	template<typename T, typename... T1> inline void print(T a, T1... other) { print(a), print(other...); }
	struct Fast_IO { ~Fast_IO() { fwrite(obuf, p3 - obuf, 1, stdout); } } io;
	template<typename T> Fast_IO& operator >> (Fast_IO &io, T &b) { return read(b), io; }
	template<typename T> Fast_IO& operator << (Fast_IO &io, T b) { return print(b), io; }
#define cout io
#define cin io
#define endl '\n'
} using namespace fast_IO;
using namespace std;
#define int long long 
//NO all in 
//NEVER get mad
//pay attention
//Clear all when start testing a new data

const int N=1e6+15;

int n,m,d;
int r[N],val[N],res[2][N];
vector<int> l[N];

void solve(int tot,int opt) 
{
	int tmp=0;
	int now=0;
	for(int i=0;i<tot;i++) 
	{
		while(now<m&&i*d>r[now+1]) now++;
		tmp+=val[now];
	}
	res[opt][0]=tmp;
	for(int i=1;i<=d;i++) 
	{
		for(auto v:l[i-1]) 
			if(r[v+1]<i+(tot-1)*d) 
				tmp+=val[v+1]-val[v];
		res[opt][i]=tmp;
	}
}

signed main() 
{
	cin>>n>>m>>d;
	for(int i=0;i<=m;i++) cin>>r[i];
	for(int i=0;i<m;i++) l[r[i+1]%d].push_back(i);
	for(int i=0;i<m;i++) cin>>val[i];
	solve(n/2,0);
	solve((n+1)/2,1);
	int ans=0;
	for(int i=0;i<d;i++) 
		ans=max(ans,res[1][i]+res[0][d-i]);
	cout<<ans<<endl;
	return 0;
}
//NO all in
//NEVER get mad
//pay attention
//Clear all when start testing a new data
```

---

### 题解 6：题解：AT_arc131_d [ARC131D] AtArcher

- 作者：include13_fAKe（UID 490484）
- 发布时间：2026-03-27 17:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n3rsikuq

感谢 [Phartial](https://www.luogu.com.cn/user/376161) 老师提供的做法。

> 观察 $1$：**一定是放在整点上最好，而且要让每一个的距离都为 $D$。**

每个间距都为 $D$ 是一个最优的情况。否则可以通过减少它使得答案整体更优。

> 观察 $2$：可以通过把一段选定区间 $[l,r]$ 的 $r$ 处的箭放至 $l-D$ 处形成新区间 $[l-D,r-D]$，$[l+D,r+D]$ 同理。

显然，所以我们只需要考虑第 $\left \lfloor \dfrac{n}{2}\right \rfloor $ 个的位置在 $[0,D)$ 之间的情况即可。

然后，同一次放置的位置只有可能形如 $\dots,x-2D,x-D,x,x+D,x+2D\dots$。（其中 $x\in[0,D)$，之前已讨论过）

紧接着是又一个重大的观察：**任何一个临界点，不可能在 $D$ 次 $x\gets x+1$ 的过程中被穿越大于一次**。所以考虑记录每个临界点在何时被穿越（或不会被穿越）。

时间复杂度 $O(n\log m+d+m)$。

```cpp
#include<bits/stdc++.h>
#define int long long
#define mp(a,b) make_pair(a,b)
using namespace std;

inline int read(){
	int a=0,b=1;
	char c=getchar();
	while(!isdigit(c)){
		if(c=='-')	b=-1;
		c=getchar();
	}
	while(isdigit(c)){
		a=(a<<1)+(a<<3)+(c-'0');
		c=getchar(); 
	}
	return a*b;
} 
inline void write(int x){
	if(x<0)	putchar('-'),x=-x;
	if(x>=10)	write(x/10);
	putchar(x%10+48);
}
inline void write1(int x){
	write(x),putchar(' ');
}
inline void write2(int x){
	write(x),putchar('\n');
}
int n,m,D;
int la,ra;
int a[5*114514];
map<int,int> r,g;	//还要考虑它的镜像  
//map<int,int> qzh;
int ans[10*114514],include13;
#undef int
int main(){
	#define int long long
//	freopen(".in","r",stdin);
	n=read(),m=read(),D=read();
	la=n/2,ra=n-1-la;
	a[1]=-la*D;
	for(int i=2;i<=n+5;i++)	a[i]=a[i-1]+D;
	for(int i=0;i<=m;i++){
		r[i]=read(),r[-i]=-r[i],r[i]++;
	}	
	for(int i=0;i<=m-1;i++)	g[i]=read(),g[-i-1]=g[i];
	r[-m-1]=-1e18,g[-m-1]=0;
	r[m+1]=1e18,g[m+1]=0;
//	for(int i=-m-1;i<=m+1;i++){
//		cout<<'$'<<i<<' '<<r[i]<<' '<<g[i]<<endl;
//	} 
//	for(int i=1;i<=n;i++){
//		
//	}
	for(int i=1;i<=n;i++){
		int L=-m-1,R=m+1;
		int mid=L+R>>1;
		while(L<R){
			if(r[mid]>a[i])	R=mid;
			else	L=mid+1;
			mid=L+R>>1;
		}
//		cout<<'#'<<a[i]<<' '<<mid-1<<' '<<r[mid-1]<<' '<<g[mid-1]<<endl;
		ans[0]+=g[mid-1];
	}
	for(int i=-m-1;i<=m+1;i++){
//		cout<<"谭总的世界-053"<<endl; 
		int l1=a[1],r1=a[n+1]-1;
		if(r[i]>=l1&&r[i]<=r1){
			int fw=(r[i]+100000000000000ll/D*D)%D;
			if(fw){
				ans[fw]+=g[i]-g[i-1];
//				 cout<<')'<<i<<' '<<fw<<' '<<r[i]<<' '<<g[i]-g[i-1]<<endl;
			}	
		}
	}
	include13=ans[0];
	for(int i=1;i<=D;i++){
		ans[i]+=ans[i-1];
//		cout<<'^'<<i<<' '<<ans[i]<<endl;
		include13=max(include13,ans[i]);
	}
	write(include13);
	return 0;
}//重振绵中荣光我辈义不容辞，重振四川荣光我辈义不容辞！ 
```

---

