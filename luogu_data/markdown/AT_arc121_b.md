# AT_arc121_b [ARC121B] RGB Matching

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心, 分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc121_b

## 题目描述

すぬけ君养了 $2N$ 只编号为 $1$ 到 $2N$ 的狗。

第 $i$ 只狗的可爱度为 $a_i$。每只狗的体色为红、绿或蓝中的一种，第 $i$ 只狗的体色为 $c_i$。$c_i$ 是 `R`、`G`、`B` 之一，`R` 表示红色，`G` 表示绿色，`B` 表示蓝色。

すぬけ君有 $N$ 间狗舍，他打算每间狗舍住进 $2$ 只狗。需要保证每只狗恰好住进一间狗舍。

当两只狗住进同一间狗舍时，这间狗舍会产生“不满”。不满程度用整数表示，若第 $i$ 只狗和第 $j$ 只狗住在同一间狗舍，若 $c_i = c_j$，则不满为 $0$，否则为 $|a_i - a_j|$。

请你求出将 $2N$ 只狗分配到 $N$ 间狗舍，每间狗舍住 $2$ 只狗后，可能产生的不满总和的最小值。

## 输入格式

输入按以下格式从标准输入读入。

> $N$  
> $a_1$ $c_1$  
> $a_2$ $c_2$  
> $\vdots$  
> $a_{2N}$ $c_{2N}$

## 输出格式

请输出将 $2N$ 只狗分配到 $N$ 间狗舍，每间狗舍住 $2$ 只狗后，可能产生的不满总和的最小值。

## 样例

### 样例输入 #1

```text
1
1 R
2 G
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
1
1 B
2 B
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
10
585 B
293 B
788 B
222 B
772 G
841 B
115 R
603 G
450 B
325 R
851 B
205 G
134 G
651 R
565 R
548 B
391 G
19 G
808 B
475 B
```

### 样例输出 #3

```text
0
```

## 提示

### 限制条件

- $1 \leq N \leq 10^{5}$
- $1 \leq a_i \leq 10^{15}$
- $a_i$ 是整数
- $c_i$ 是 `R`、`G`、`B` 之一

### 样例解释 1

- 第 $1$ 只狗的可爱度为 $1$，第 $2$ 只狗的可爱度为 $2$。
- 因为 $c_1 \neq c_2$，所以不满为 $1$。

### 样例解释 2

- 第 $1$ 只狗的可爱度为 $1$，第 $2$ 只狗的可爱度为 $2$。
- 因为 $c_1 = c_2$，所以不满为 $0$。

由 ChatGPT 4.1 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：AT_arc121_b [ARC121B] RGB Matching

- 作者：_TwilightSnow_（UID 846041）
- 发布时间：2025-07-21 20:55
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/9b2mkzha

认为大多数的其它的贪心题解都写复杂了。

~~话说这个翻译怎么这么奇怪？~~

我们发现，各个颜色的巧克力的数量无非就这两种情况：

1. 三种颜色的数量都是偶数，这种情况就很好处理，我们直接把同一颜色的巧克力两两配对，答案为 $0$。
2. 有两种颜色的巧克力的数量是奇数，那么，答案要么是这两者中差值最小的数的差值，要么是它们分别与第三者的最小差值的和，两者取一个最小值即可。

看到这里有的人可能会奇怪 —— 万一情况二中那两个巧克力配对的是第三者中的相同的巧克力怎么办？这也正是代码简化的关键，假若考虑这一点，那么整个代码会非常复杂。

我们想想为啥可以这样算，首先可以得出结论，第三者相同的情况一定是不优的，为啥？我们可以把它转换为一个线段上的问题，将它们的美味值看做线段上的点，设它们的美味值分别为 $x, y, z$，那么 $\vert x - z \vert + \vert y - z\vert \ge \vert x - y \vert$。你想嘛，第三个点要么在中间，这个时候是相等的，要么在两边，这个时候是大于的。举个例子，这三个颜色的巧克力的美味值为 $3,5,7$，那么 $\vert 3 - 7 \vert + \vert 5 - 7 \vert = 4 + 2 = \vert -2 \vert$，若为 $3, 5, 2$，那么 $\vert 3 - 2 \vert + \vert 5 - 2\vert = 1 + 3 = 4 > \vert 3 - 5 \vert$。所以，出现这种情况那么它一定不是最优的，而我们又取的是最小值，所以不用处理。

这样，整一个代码就会非常简单，我们只需要封装一个计算函数，里面用二分查找计算最小差值，最后调用三次函数求最小值即可。

具体看代码。

```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long
#define VI vector<int>
#define sz(a) a.size()
#define all(a) a.begin(), a.end()
#define up(i, s, t) for (int i = s; i <= t; i++)
#define dw(i, s, t) for (int i = s; i >= t; i--)

signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	
	int n; VI col[3];
	cin >> n;
	string ss = "RGB";
	up(i, 1, 2 * n) {
		int x; char c;
		cin >> x >> c;
		col[ss.find(c)].push_back(x); // 可以用字符串来编号，这样就不用写那么多 if 了。
	}
	if (sz(col[0]) % 2 == 0 && sz(col[1]) % 2 == 0 && sz(col[2]) % 2 == 0)
		return cout << 0, 0;
	// 简化问题，假设 col[0] 和 col[1] 的巧克力数量是偶数
	if (sz(col[0]) % 2 == 0) swap(col[0], col[2]);
	else if (sz(col[1]) % 2 == 0) swap(col[1], col[2]);
	up(i, 0, 2) sort(all(col[i])); // 全部排序，为后面的二分查找
	auto cal = [&](int c1, int c2) {
		int res = 1e18;
		for (int t : col[c1]) {
			auto tt = lower_bound(all(col[c2]), t); // lower_bound计算最小差值
			if (tt != end(col[c2])) res = min(res, *tt - t);
			if (tt != begin(col[c2])) res = min(res, t - *prev(tt));
			// 最小差值要么是第一个大于等于我的数，要么是最后一个小于我的数
		}
		return res;
	};
	cout << min(cal(0, 1), cal(0, 2) + cal(1, 2)); // 调用函数求最小值
	
	return 0;
}
```

~~估计是贪心题解中最短的了。~~

---

### 题解 2：AT_arc121_b [ARC121B] RGB Matching

- 作者：dog_emperor（UID 989007）
- 发布时间：2024-01-12 12:30
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xgomdtb1

**[题目传送门](https://www.luogu.com.cn/problem/AT_arc121_b)**

## 题意

有 $2N$ 个巧克力，每个巧克力都有一个满意值和一个颜色。现在我们要把 $2N$ 个巧克力分成 $N$ 组，每组 $2$ 个，每组两个颜色不一样的话，我们的不满意值就要加上这两个巧克力满意度相减的绝对值，求怎么分组能让不满意度最小。

## 思路

首先，暴力配对，需要 $O(n^2)$ 的复杂度，肯定不能过的，这时候就要开始优化啦！

看到最小的字眼，第一反应想到的肯定是**贪心**。

贪心的策略是什么？详见以下几点：

- 我们注意到，必须是要两个巧克力的颜色不一样才能让我们的不满意度增加的，也就是说我们要尽量地让每组巧克力的颜色不一样，这是第一要考虑的策略。

- 考虑完上面的策略以后，现在我们可以统计一下每个颜色的巧克力。这就不容易想到，如果每种颜色的巧克力他的个数都是**偶数**，那肯定是都能分完的。那么我们就直接输出 $0$，因为根本不会有颜色不同的一组。

- 否则的话，我们思考随便两种颜色为奇数（其他的也是一样的），比如颜色 A 和 B 都为奇数，我们要选出 A 和 B 颜色中相差最小的那一组，拿出来，然后拿满意值得绝对值加入答案。

因为可能需要排序，所以时间复杂度降为 $O(n \log n)$。

---

### 题解 3：题解：AT_arc121_b [ARC121B] RGB Matching

- 作者：zhengpie（UID 677078）
- 发布时间：2026-04-08 17:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0g5o9rh4

认为我的题解应该是目前做法中最简洁的。

### 思路

首先，如果三种体色的数量都是偶数，那么直接输出 $0$。

否则考虑必有一种体色的狗的数量是偶数，不妨记其颜色为 $1$，另外两种体色为 $2$ 与 $3$，则有以下两种情况：

1. 只有一间狗舍的体色不同，颜色为 $(2,3)$。
2. 有两间狗舍的体色不同，颜色分别为 $(1,3)$ 与 $(1,2)$。

注意到如果情况 $2$ 将一只狗同时放入了两个狗舍，那么这种情况的两个狗舍里的另外两只狗会在情况 $1$ 里被记录，所以**无需考虑一个狗被同时放入两个狗舍里的情况**。

那么我们就只需做对于一个数列，查询其内部颜色不同的点的绝对值之差的最小值。这只需要排序排一下就行了。

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define ioimprove(); ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
#define FILE(x); freopen(x".in","r",stdin);freopen(x".out","w",stdout);
struct node
{
	int x;
    char c;
}a[214514];
int n,cntr,cntg,cntb;
char kick,alive1,alive2;
stack<int> q;
bool cmp(node x,node y)
{
	return x.x < y.x;
}
int calc(char cr1,char cr2)
{
	int res = 21474836470000000;//注意 a[i] 的上限是 10 的 15 次方 
	while(!q.empty()) q.pop();
	for(int i = 1;i <= 2 * n;i++)
	{
		if(a[i].c != cr1 && a[i].c != cr2) continue;
		if(q.empty()) {q.push(i);continue;}
		if(a[i].c == a[q.top()].c) {q.pop();q.push(i);continue;}
		if(a[i].c != a[q.top()].c) {res = min(res,a[i].x - a[q.top()].x),q.push(i);}
	}
	return res;
}
signed main()
{
	ioimprove();
	cin>>n;
	for(int i = 1;i <= 2 * n;i++)
	{
		cin>>a[i].x>>a[i].c;
		if(a[i].c == 'R') cntr++;
		if(a[i].c == 'G') cntg++;
		if(a[i].c == 'B') cntb++;
	}
	if(cntr % 2 == 0 && cntg % 2 == 0 && cntb % 2 == 0) return puts("0"),0;
	if(!(cntr & 1)) kick = 'R',alive1 = 'G',alive2 = 'B';
	if(!(cntg & 1)) kick = 'G',alive1 = 'R',alive2 = 'B';
	if(!(cntb & 1)) kick = 'B',alive1 = 'G',alive2 = 'R';
	sort(a + 1,a + 2 * n + 1,cmp);
	cout<<min(calc(alive1,alive2),(calc(alive1,kick) + calc(alive2,kick)));
	
	return 0;
}
```

---

### 题解 4：题解：AT_arc121_b [ARC121B] RGB Matching

- 作者：Roy_Kafe（UID 553659）
- 发布时间：2025-05-21 16:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/owh6uedk

一个 DP 解法：排完序后如果有要产生不满意度的两块巧克力，这两块一定是相邻的，否则可以通过调整到相邻的位置使得答案不劣于原来的情况。

基于这个结论，设状态 $f_{p, 0/1, 0/1, 0/1}$ 表示考虑到第 $p$ 块巧克力，不产生不满意度的三种巧克力的个数分别是奇数还是偶数时，答案的最小值。每次转移有两种情况：

- 后面的一块巧克力不产生不满意度；
- 后面的两块巧克力配对，产生不满意度。

按照这个转移写，感觉代码比贪心简单。

```cpp
#include <bits/stdc++.h>
#define lowbit(x) (x & (-x))
using namespace std;

const int N = 200010;
int n, m; long long f[N][2][2][2];
struct node {long long p; char c;} a[N];
inline bool cmp(node u, node v) {return u.p < v.p;}
inline void check(long long &now, long long comp) {now = min(now, comp);}

int main()
{
//	freopen("text.in", "r", stdin);
//	freopen("prog.out", "w", stdout);
	ios::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> n; n *= 2;
	for(int i = 1; i <= n; ++i) cin >> a[i].p >> a[i].c;
	sort(a + 1, a + n + 1, cmp);
	memset(f, 0x3f, sizeof(f));
	f[0][0][0][0] = 0;
	for(int p = 0; p < n; ++p)
	{
		for(int i = 0; i <= 1; ++i)
		{
			for(int j = 0; j <= 1; ++j)
			{
				for(int k = 0; k <= 1; ++k)
				{
					check(f[p + 1][i ^ (a[p + 1].c == 'R')][j ^ (a[p + 1].c == 'G')][k ^ (a[p + 1].c == 'B')], f[p][i][j][k]);
					if(p + 2 <= n) check(f[p + 2][i][j][k], f[p][i][j][k] + (a[p + 2].p - a[p + 1].p));
				}
			}
		}
	}
	cout << f[n][0][0][0] << '\n';
	return 0;
}
/*

*/
```

---

### 题解 5：[ARC121B] RGB Matching 题解

- 作者：HappyJaPhy（UID 373905）
- 发布时间：2023-12-16 19:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/w9km7m41

# 题意
- 有 $2N$ 个物品，每个物品有可爱度 $a_i$ 和颜色 $c_i$，将其两两配对。假设物体 $i$ 和 $j$ 配对，则 $c_i\neq c_j$，则会增加 $|a_i-a_j|$ 的不满意度，求最小的不满意度。

# 分析
- 这道题可以贪心解决。我们尽量让每一对物品颜色相同，令每种颜色的总个数为 $cnt_c$，则：
1. 若 $cnt_R$、$cnt_G$、$cnt_B$ 均为偶数，则答案为 $0$。
2. 若 $cnt_R$ 和 $cnt_G$ 为奇数（其余情况同理），那么我们将颜色为 R 和 G 的物品个留出一个配对，剩余的物品以相同颜色两两配对；也可以将一个 R 和一个 B 配对，再把一个 G 和一个 B 配对。取这两种情况的最小值即可。
- 时间复杂度 $O(n\log n)$。

# AC 代码
```cpp
#include <bits/stdc++.h>
#define int long long
#define inf 1e18
#define N 200005
using namespace std;
int n;
vector<int> a[4];

inline int read(int &x) {
	char ch = x = 0;
	while (ch < '0' || ch > '9')
		ch = getchar();
	while (ch >= '0' && ch <= '9') {
		x = (x << 1) + (x << 3) + ch - 48;
		ch = getchar();
	}
	return x;
}

inline int calc(int u, int v) {
	int ans = inf;
	if (a[v].empty()) {
		return ans;
	}
	int lu = a[u].size(), lv = a[v].size(), j = 0;
	for (int i = 0; i < lu; i++) { //求取差值最小的那一对
		while (j + 1 < lv && a[v][j + 1] <= a[u][i]) { //尺取法
			j++;
		}
		ans = min(ans, abs(a[u][i] - a[v][j]));
		if (j + 1 < lv) {
			ans = min(ans, abs(a[u][i] - a[v][j + 1]));
		}
	}
	return ans;
}

signed main() {
	read(n);
	n <<= 1;
	char ch = 0;
	int x;
	for (int i = 1; i <= n; i++) {
		read(x);
		ch = getchar();
		while (ch < 'A' || ch > 'Z') ch = getchar();
		if (ch == 'R') a[1].push_back(x);
		else if (ch == 'G') a[2].push_back(x);
		else a[3].push_back(x);
	}
	vector<int> res;
	for (int i = 1; i <= 3; i++) {
		sort(a[i].begin(), a[i].end());
		if (a[i].size() % 2 == 1) {
			res.push_back(i);
		}
	}
	if (res.empty()) {
		printf("0");
		return 0;
	}
	int u = res[0], v = res[1], w = 6 - u - v;
	int uv = calc(u, v);
	int uw = calc(u, w);
	int vw = calc(v, w);
	printf("%lld", min(uv, uw + vw));
	return 0;
}
```
- 感谢观看！留个赞吧~

---

### 题解 6：[ARC121B] RGB Matching 题解

- 作者：DengDuck（UID 501947）
- 发布时间：2023-12-05 20:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ir3hwevg

性质 $1$：最优方案每两种颜色之间不会有两对元素配对。

证明：选择两对异色配对，让其与另外一个同色的配对，代价为 $0$，只会更优。

性质 $2$：最优方案异色元素配对不超过两对。

证明：满足性质 $1$ 下，显然不可能是三对以上，三对也不行，三对就是每两种颜色都都要配对，这样这三对每种颜色都出现了两次，不如改成同色的配对。

所以只有三种情况：

- 每种颜色数量都为偶数，都同色配对，代价为 $0$。
- 有两种颜色数量为奇数，让这两种颜色配对一组。
- 有两种颜色数量为奇数，让数量为偶数的颜色与这两种颜色分别配对一组。

容易用 `set` 维护前驱后继，然后就可以求其他数组里与某个值相差最小的值，然后后两种情况维护就比较简单。

时间复杂度为 $\mathcal O(n\log n)$。

```cpp
#include<bits/stdc++.h>
#define LL long long
#define LF long double
#define pLL pair<LL,LL>
#define pb push_back
//#define fir first
//#define sec second
using namespace std;
const LL inf=1e15;
const LL N=2e5+5;
//const LL M;
//const LL mod;
//const LF eps;
//const LL P;
LL n,cnt[3],x,ans=inf,pre[N],suf[N];
vector<LL>v[3];
char c[5];
set<LL>s,s1;
int main()
{
	scanf("%lld",&n);
	for(int i=1;i<=2*n;i++)
	{
		scanf("%lld",&x);
		scanf("%s",c);
		LL t;
		if(c[0]=='R')t=0;
		if(c[0]=='G')t=1;
		if(c[0]=='B')t=2;
		v[t].pb(x),cnt[t]++;
	}
	if(cnt[0]%2==0&&cnt[1]%2==0&&cnt[2]%2==0)
	{
		puts("0");
		return 0;
	}
	if(cnt[1]%2==0)swap(cnt[1],cnt[0]),swap(v[1],v[0]);
	if(cnt[2]%2==0)swap(cnt[2],cnt[0]),swap(v[2],v[0]);
	for(LL i:v[2])s.insert(i);
	for(LL i:v[1])s1.insert(i);
	for(LL i:v[1])
	{
		auto t1=s.lower_bound(i);
		LL t=inf;
		if(t1!=s.end())t=min(t,*t1-i);
		if(t1!=s.begin())t=min(t,i-*(--t1));
		
		ans=min(ans,t);
	}
	pre[0]=inf,suf[cnt[0]+1]=inf;
	for(int i=1;i<=cnt[0];i++)
	{
		auto t1=s1.lower_bound(v[0][i-1]);
		LL t=inf;
		if(t1!=s1.end())t=min(t,*t1-v[0][i-1]);
		if(t1!=s1.begin())t=min(t,v[0][i-1]-*(--t1));
		
		pre[i]=suf[i]=t;
	}
	for(int i=1;i<=cnt[0];i++)pre[i]=min(pre[i],pre[i-1]);
	for(int i=cnt[0];i>=1;i--)suf[i]=min(suf[i],suf[i+1]);
	for(int i=1;i<=cnt[0];i++)
	{
		auto t1=s.lower_bound(v[0][i-1]);
		LL t=inf;
		if(t1!=s.end())t=min(t,*t1-v[0][i-1]);
		if(t1!=s.begin())t=min(t,v[0][i-1]-*(--t1));
		
		ans=min(ans,t+min(pre[i-1],suf[i+1]));	
	}	
	printf("%lld",ans);
	return 0;
}
//RP++
```

---

### 题解 7：题解：AT_arc121_b [ARC121B] RGB Matching

- 作者：Luke_xiao（UID 1542267）
- 发布时间：2026-08-14 16:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4lbnfa54

### 题意简述
有 $2N$ 只狗，每张有 $A_i$ 和颜色（`R`/`G`/`B`）。相同颜色配对代价为 $0$，不同颜色配对代价为不满值差的绝对值，求最小总代价。
### 思路
如果三种颜色的数量都是偶数，全部同色配对，答案为 $0$。

否则，恰好有两种颜色数量为奇数，另一种为偶数。设奇数类为 $A$ 和 $B$，偶数类为 $C$。

此时所有配对方案中，跨颜色配对的数量只有两种可能：

- 配对 $A-B$：代价为 $A$ 和 $B$ 中某两个元素的最小差值。

- 配对 $A-C$ 和 $A-C$：分别与最近的 $C$ 配对，代价为这两个距离之和。**注意：不能选到同一个 $C$ 颜色的狗配对。**

多于两对跨色配对只会增加代价，所以最优解一定属于以上两种情况。

### 代码
先预处理出左右离自己最近的另外两种颜色，然后按照两种情况分类讨论即可。

时间复杂度 $O(N\log N)$（算之前要先给 $A_i$ 排序），空间复杂度 $O(N)$。

最后，**记得开 `long long`！**
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N = 2e5 + 5;
int n, lr[N], rr[N], lg[N], rg[N], lb[N], rb[N];
struct card {int a; char c;} ac[N];
bool cmp(card x, card y) {return x.a < y.a;}
signed main() {
	cin >> n;
	n <<= 1;
	int lstr = 1e18, lstg = 1e18, lstb = 1e18;
	int numr = 0, numg = 0, numb = 0;
	for(int i = 1; i <= n; i++) cin >> ac[i].a >> ac[i].c;
	sort(ac + 1, ac + n + 1, cmp);
	for(int i = 1; i <= n; i++) {
		if(ac[i].c == 'R') {
			numr++;
			lstr = ac[i].a;
			lr[i] = 0;
			lg[i] = lstg;
			lb[i] = lstb;
		} else if(ac[i].c == 'G') {
			numg++;
			lstg = ac[i].a;
			lr[i] = lstr;
			lg[i] = 0;
			lb[i] = lstb;
		} else if(ac[i].c == 'B') {
			numb++;
			lstb = ac[i].a;
			lr[i] = lstr;
			lg[i] = lstg;
			lb[i] = 0;
		}
	}
	lstr = lstg = lstb = 1e18;
	for(int i = n; i >= 1; i--) {
		if(ac[i].c == 'R') {
			lstr = ac[i].a;
			rr[i] = 0;
			rg[i] = lstg;
			rb[i] = lstb;
		} else if(ac[i].c == 'G') {
			lstg = ac[i].a;
			rr[i] = lstr;
			rg[i] = 0;
			rb[i] = lstb;
		} else if(ac[i].c == 'B') {
			lstb = ac[i].a;
			rr[i] = lstr;
			rg[i] = lstg;
			rb[i] = 0;
		}
	}
	int cntr = numr, cntg = numg, cntb = numb;
	numr = max(numr, 0ll) % 2;
	numg = max(numg, 0ll) % 2;
	numb = max(numb, 0ll) % 2;
	int minrg = 1e18, mingb = 1e18, minrb = 1e18;
	for(int i = 1; i <= n; i++) {
		if(ac[i].c == 'R') {
			minrg = min(minrg, min(abs(ac[i].a - lg[i]), abs(rg[i] - ac[i].a)));
			minrb = min(minrb, min(abs(ac[i].a - lb[i]), abs(rb[i] - ac[i].a)));
		} else if(ac[i].c == 'G') {
			minrg = min(minrg, min(abs(ac[i].a - lr[i]), abs(rr[i] - ac[i].a)));
			mingb = min(mingb, min(abs(ac[i].a - lb[i]), abs(rb[i] - ac[i].a)));
		} else if(ac[i].c == 'B') {
			minrb = min(minrb, min(abs(ac[i].a - lr[i]), abs(rr[i] - ac[i].a)));
			mingb = min(mingb, min(abs(ac[i].a - lg[i]), abs(rg[i] - ac[i].a)));
		}
	}
	if(!numr && !numg && !numb) cout << 0;
	else if(numr && numg) {
		int ans = minrg;
		if(!cntb) {
			cout << ans;
			return 0;
		}
		int rbrb = 1e18, gbgb = 1e18;
		int cnrb = -1, cngb = -1;
		for(int i = 1; i <= n; i++) {
			if(ac[i].c == 'B') {
				if(min(abs(ac[i].a - lr[i]), abs(rr[i] - ac[i].a)) < rbrb) 
					rbrb = min(abs(ac[i].a - lr[i]), abs(rr[i] - ac[i].a)), cnrb = i;
			}
		}
		for(int i = 1; i <= n; i++) {
			if(ac[i].c == 'B') {
				if(min(abs(ac[i].a - lg[i]), abs(rg[i] - ac[i].a)) < gbgb && i != cnrb) 
					gbgb = min(abs(ac[i].a - lg[i]), abs(rg[i] - ac[i].a)), cngb = i;
			}
		}
		ans = min(ans, rbrb + gbgb);
		rbrb = 1e18, gbgb = 1e18;
		cnrb = -1, cngb = -1;
		for(int i = 1; i <= n; i++) {
			if(ac[i].c == 'B') {
				if(min(abs(ac[i].a - lg[i]), abs(rg[i] - ac[i].a)) < gbgb) 
					gbgb = min(abs(ac[i].a - lg[i]), abs(rg[i] - ac[i].a)), cngb = i;
			}
		}
		for(int i = 1; i <= n; i++) {
			if(ac[i].c == 'B') {
				if(min(abs(ac[i].a - lr[i]), abs(rr[i] - ac[i].a)) < rbrb && i != cngb) 
					rbrb = min(abs(ac[i].a - lr[i]), abs(rr[i] - ac[i].a)), cnrb = i;
			}
		}
		ans = min(ans, rbrb + gbgb);
		cout << ans;
	} else if(numr && numb) {
		int ans = minrb;
		if(!cntg) {
			cout << ans;
			return 0;
		}
		int rgrg = 1e18, gbgb = 1e18;
		int cnrg = -1, cngb = -1;
		for(int i = 1; i <= n; i++) {
			if(ac[i].c == 'G') {
				if(min(abs(ac[i].a - lr[i]), abs(rr[i] - ac[i].a)) < rgrg) 
					rgrg = min(abs(ac[i].a - lr[i]), abs(rr[i] - ac[i].a)), cnrg = i;
			}
		}
		for(int i = 1; i <= n; i++) {
			if(ac[i].c == 'G') {
				if(min(abs(ac[i].a - lb[i]), abs(rb[i] - ac[i].a)) < gbgb && i != cnrg) 
					gbgb = min(abs(ac[i].a - lb[i]), abs(rb[i] - ac[i].a)), cngb = i;
			}
		}
		ans = min(ans, rgrg + gbgb);
		rgrg = 1e18, gbgb = 1e18;
		cnrg = -1, cngb = -1;
		for(int i = 1; i <= n; i++) {
			if(ac[i].c == 'G') {
				if(min(abs(ac[i].a - lb[i]), abs(rb[i] - ac[i].a)) < gbgb) 
					gbgb = min(abs(ac[i].a - lb[i]), abs(rb[i] - ac[i].a)), cngb = i;
			}
		}
		for(int i = 1; i <= n; i++) {
			if(ac[i].c == 'G') {
				if(min(abs(ac[i].a - lr[i]), abs(rr[i] - ac[i].a)) < rgrg && i != cngb) 
					rgrg = min(abs(ac[i].a - lr[i]), abs(rr[i] - ac[i].a)), cnrg = i;
			}
		}
		ans = min(ans, rgrg + gbgb);
		cout << ans;
	} else if(numg && numb) {
		int ans = mingb;
		if(!cntr) {
			cout << ans;
			return 0;
		}
		int rgrg = 1e18, rbrb = 1e18;
		int cnrg = -1, cnrb = -1;
		for(int i = 1; i <= n; i++) {
			if(ac[i].c == 'R') {
				if(min(abs(ac[i].a - lg[i]), abs(rg[i] - ac[i].a)) < rgrg) 
					rgrg = min(abs(ac[i].a - lg[i]), abs(rg[i] - ac[i].a)), cnrg = i;
			}
		}
		for(int i = 1; i <= n; i++) {
			if(ac[i].c == 'R') {
				if(min(abs(ac[i].a - lb[i]), abs(rb[i] - ac[i].a)) < rbrb && i != cnrg) 
					rbrb = min(abs(ac[i].a - lb[i]), abs(rb[i] - ac[i].a)), cnrb = i;
			}
		}
		ans = min(ans, rgrg + rbrb);
		rgrg = 1e18, rbrb = 1e18;
		cnrg = -1, cnrb = -1;
		for(int i = 1; i <= n; i++) {
			if(ac[i].c == 'R') {
				if(min(abs(ac[i].a - lb[i]), abs(rb[i] - ac[i].a)) < rbrb) 
					rbrb = min(abs(ac[i].a - lb[i]), abs(rb[i] - ac[i].a)), cnrb = i;
			}
		}
		for(int i = 1; i <= n; i++) {
			if(ac[i].c == 'R') {
				if(min(abs(ac[i].a - lg[i]), abs(rg[i] - ac[i].a)) < rgrg && i != cnrb) 
					rgrg = min(abs(ac[i].a - lg[i]), abs(rg[i] - ac[i].a)), cnrg = i;
			}
		}
		ans = min(ans, rgrg + rbrb);
		cout << ans;
	}
	return 0;
}
```

---

### 题解 8：RGB Matching 题解

- 作者：zhaomumu1218（UID 718667）
- 发布时间：2023-12-09 23:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rbqocode

### 题意
有 $2n$ 块巧克力，每个巧克力都有颜色和美味度。每次吃掉两个巧克力，如果他们颜色一样，不满意度为 $0$ 否则不满意度是他们美味度的差。求最小不满意度。
### 思路
把同一种颜色的巧克力放到同一个数组里，统计出长度后会出现这两种情况：
1. 两个数组长度是奇数，一个数组长度是偶数。
2. 三个数组长度都是偶数。
***
先看第一种情况。在两个长度为奇数的数组里找美味度相差最少的两块巧克力，把他们一起吃掉，剩下巧克力的跟同颜色一起吃掉。但是这样并不一定是最优的，比如 
```
2
100 R
100 G
0 G
0 B
```
可以把第 $1$ 和第 $2$ 块巧克力一起吃掉，再把后两块一起吃掉，不满意度为 $0$。按照上述的方法做，得到的结果是 $100$，错了！

观察数据可以发现，用那两个长度为奇数的数组分别在长度为偶数的数组里找差值最小的两个数，求那两个数的和就行了。这样也不一定是最优的，跟上面那种方法得到的答案取最小值就行了。

第二种情况答案就是 $0$。
### 代码
前三个部分基本一样，因为我很懒，所以只批注第 $1$ 个部分了。
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
pair<int,char>a[200010];
int lenr,leng,lenb,ans=2000000000000010,r[200010],g[200010],b[200010],n;
signed main(){
    scanf("%lld",&n);
    n*=2;
    for(int i=1;i<=n;i++) scanf("%lld",&a[i].first),cin>>a[i].second;
    for(int i=1;i<=n;i++){
        if(a[i].second=='R') r[++lenr]=a[i].first;
        if(a[i].second=='G') g[++leng]=a[i].first;
        if(a[i].second=='B') b[++lenb]=a[i].first;
    }
    int rr=(lenr%2),gg=(leng%2),bb=(lenb%2);
    sort(r+1,r+1+lenr);
    sort(g+1,g+1+leng);
    sort(b+1,b+1+lenb);
    if(rr&&gg){
        for(int i=1;i<=lenr;i++){
            int z=*lower_bound(g+1,g+1+leng,r[i]),y=z++;
            ans=min(ans,min(abs(r[i]-z),abs(y-r[i])));
        }
        for(int i=1;i<=leng;i++){
            int z=*lower_bound(r+1,r+1+lenr,g[i]),y=z++;
            ans=min(ans,min(abs(g[i]-z),abs(y-g[i])));
        }//在长度为奇数的两个数组中找最接近的两个数
        int ls=2000000000000010,yl=0,lsl=2000000000000010;
        for(int i=1;i<=lenr;i++){
            auto zz=lower_bound(b+1,b+1+lenb,r[i]),yy=g,xx=g;
            yy=zz++;
            zz--,zz--,xx=zz,zz++,zz++;
            int z=*zz,y=*yy,x=*xx;
            int lls=abs(r[i]-z),yls=zz-b;
            if(lls>abs(y-r[i])) lls=abs(y-r[i]),yls=yy-b;
            if(lls>abs(x-r[i])) lls=abs(x-r[i]),yls=xx-b;
            if(ls>lls) ls=lls,yl=yls;
        }
        for(int i=1;i<=leng;i++){
            auto zz=lower_bound(b+1,b+1+lenb,g[i]),xx=g,yy=g;
            zz--,xx=zz,zz++,zz++,yy=zz,zz--;
            int z=*zz,y=*yy,x=*xx;
            if(zz-b!=yl) lsl=min(lsl,abs(z-g[i]));
            if(yy-b!=yl) lsl=min(lsl,abs(y-g[i]));
            if(xx-b!=yl) lsl=min(lsl,abs(x-g[i]));
        }
        ans=min(ans,ls+lsl);//用两个长度为奇数的数组在长度为偶数的数组里找差值最小的两个数，求那两个数的和。
        ls=2000000000000010,yl=0,lsl=2000000000000010;
        for(int i=1;i<=leng;i++){
            auto zz=lower_bound(b+1,b+1+lenb,g[i]),yy=zz++,xx=g;
            zz--,zz--,xx=zz,zz++,zz++;
            int z=*zz,y=*yy,x=*xx;
            int lls=abs(g[i]-z),yls=zz-b;
            if(lls>abs(y-g[i])) lls=abs(y-g[i]),yls=yy-b;
            if(lls>abs(x-g[i])) lls=abs(x-g[i]),yls=xx-b;
            if(ls>lls) ls=lls,yl=yls;
        }
        for(int i=1;i<=lenr;i++){
            auto zz=lower_bound(b+1,b+1+lenb,r[i]),yy=g,xx=g;
            zz--,xx=zz,zz++,zz++,yy=zz,zz--;
            int z=*zz,y=*yy,x=*xx;
            if(zz-b!=yl) lsl=min(lsl,abs(z-r[i]));
            if(yy-b!=yl) lsl=min(lsl,abs(y-r[i]));
            if(xx-b!=yl) lsl=min(lsl,abs(x-r[i]));
        }
        ans=min(ans,ls+lsl);// 不要忘记把顺序倒过来再做一次
    }
    else if(rr&&bb){
        for(int i=1;i<=lenr;i++){
            auto zz=lower_bound(b+1,b+1+lenb,r[i]),yy=zz++;
            int z=*zz,y=*yy;
            ans=min(ans,min(abs(r[i]-z),abs(y-r[i])));
        }
        for(int i=1;i<=lenb;i++){
            auto zz=lower_bound(r+1,r+1+lenr,b[i]),yy=zz++;
            int z=*zz,y=*yy;
            ans=min(ans,min(abs(b[i]-z),abs(y-b[i])));
        }
        int ls=2000000000000010,yl=0,lsl=2000000000000010;
        for(int i=1;i<=lenr;i++){
            auto zz=lower_bound(g+1,g+1+leng,r[i]),yy=zz++,xx=g;
            zz--,zz--,xx=zz,zz++,zz++;
            int z=*zz,y=*yy,x=*xx;
            int lls=abs(r[i]-z),yls=zz-g;
            if(lls>abs(y-r[i])) lls=abs(y-r[i]),yls=yy-g;
            if(lls>abs(x-r[i])) lls=abs(x-r[i]),yls=xx-g;
            if(ls>lls) ls=lls,yl=yls;
        }
        for(int i=1;i<=lenb;i++){
            auto zz=lower_bound(g+1,g+1+leng,b[i]),yy=g,xx=g;
            zz--,xx=zz,zz++,zz++,yy=zz,zz--;
            int z=*zz,y=*yy,x=*xx;
            if(zz-g!=yl) lsl=min(lsl,abs(z-b[i]));
            if(yy-g!=yl) lsl=min(lsl,abs(y-b[i]));
            if(xx-g!=yl) lsl=min(lsl,abs(x-b[i]));
        }
        ans=min(ans,ls+lsl);
        ls=2000000000000010,yl=0,lsl=2000000000000010;
        for(int i=1;i<=lenb;i++){
            auto zz=lower_bound(g+1,g+1+leng,b[i]),yy=zz++,xx=g;
            zz--,zz--,xx=zz,zz++,zz++;
            int z=*zz,y=*yy,x=*xx;
            int lls=abs(b[i]-z),yls=zz-g;
            if(lls>abs(y-b[i])) lls=abs(y-b[i]),yls=yy-g;
            if(lls>abs(x-b[i])) lls=abs(x-b[i]),yls=xx-g;
            if(ls>lls) ls=lls,yl=yls;
        }
        for(int i=1;i<=lenr;i++){
            auto zz=lower_bound(g+1,g+1+leng,r[i]),yy=g,xx=g;
            zz--,xx=zz,zz++,zz++,yy=zz,zz--;
            int z=*zz,y=*yy,x=*xx;
            if(zz-g!=yl) lsl=min(lsl,abs(z-r[i]));
            if(yy-g!=yl) lsl=min(lsl,abs(y-r[i]));
            if(xx-g!=yl) lsl=min(lsl,abs(x-r[i]));
        }
        ans=min(ans,ls+lsl);
    }
    else if(gg&&bb){
        for(int i=1;i<=leng;i++){
            int z=*lower_bound(b+1,b+1+lenb,g[i]),y=z++;
            ans=min(ans,min(abs(g[i]-z),abs(y-g[i])));
        }
        for(int i=1;i<=lenb;i++){
            int z=*lower_bound(g+1,g+1+leng,b[i]),y=z++;
            ans=min(ans,min(abs(b[i]-z),abs(y-b[i])));
        }
        int ls=2000000000000010,yl=0,lsl=2000000000000010;
        for(int i=1;i<=leng;i++){
            auto zz=lower_bound(r+1,r+1+lenr,g[i]),yy=zz++,xx=g;
            zz--,zz--,xx=zz,zz++,zz++;
            int z=*zz,y=*yy,x=*xx;
            int lls=abs(g[i]-z),yls=zz-r;
            if(lls>abs(y-g[i])) lls=abs(y-g[i]),yls=yy-r;
            if(ls>lls) ls=lls,yl=yls;
        }
        for(int i=1;i<=lenb;i++){
            auto zz=lower_bound(r+1,r+1+lenr,b[i]),yy=g,xx=g;
            zz--,xx=zz,zz++,zz++,yy=zz,zz--;
            int z=*zz,y=*yy,x=*xx;
            if(zz-r!=yl) lsl=min(lsl,abs(z-b[i]));
            if(yy-r!=yl) lsl=min(lsl,abs(y-b[i]));
            if(xx-r!=yl) lsl=min(lsl,abs(x-b[i]));
        }
        ans=min(ans,ls+lsl);
        ls=2000000000000010,yl=0,lsl=2000000000000010;
        for(int i=1;i<=lenb;i++){
            auto zz=lower_bound(r+1,r+1+lenr,b[i]),yy=zz++,xx=g;
            zz--,zz--,xx=zz,zz++,zz++;
            int z=*zz,y=*yy,x=*xx;
            int lls=abs(b[i]-z),yls=zz-r;
            if(lls>abs(y-b[i])) lls=abs(y-b[i]),yls=yy-r;
            if(lls>abs(x-b[i])) lls=abs(x-b[i]),yls=xx-r;
            if(ls>lls) ls=lls,yl=yls;
        }
        for(int i=1;i<=leng;i++){
            auto zz=lower_bound(r+1,r+1+lenr,g[i]),yy=g,xx=g;
            zz--,xx=zz,zz++,zz++,yy=zz,zz--;
            int z=*zz,y=*yy,x=*xx;
            if(zz-b!=yl) lsl=min(lsl,abs(z-g[i]));
            if(yy-b!=yl) lsl=min(lsl,abs(y-g[i]));
            if(xx-b!=yl) lsl=min(lsl,abs(x-g[i]));
        }
        ans=min(ans,ls+lsl);
    }
    else ans=0;
    printf("%lld",ans);
    return 0;
}
```

---

