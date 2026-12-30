# AT_arc223_e [ARC223E] Yin-Yang Two Bits Insertion

- 难度：省选/NOI−（difficulty=6）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc223_e

## 题目描述

给定整数序列 $A = (A_1, A_2, \dots, A_N)$ 和 $B = (B_1, B_2, \dots, B_M)$，它们的长度均不小于 $2$，元素仅由 $0$ 和 $1$ 组成。  
你可以对 $A$ 执行以下操作任意次：

- 选择一个整数 $i$，满足 $1 \leq i \leq |A|-1$。
- 在 $A_i$ 和 $A_{i+1}$ 之间，按顺序插入 $1-A_i$ 和 $1-A_{i+1}$。

请判断是否可以通过若干次上述操作，使 $A$ 变为 $B$。

对于每组输入数据共需解答 $T$ 组测试用例。

## 输入格式

输入由标准输入给出，格式如下：

> $T$  
> $\mathrm{case}_1$  
> $\mathrm{case}_2$  
> $\vdots$  
> $\mathrm{case}_T$

每组测试用例 $\mathrm{case}_t$ 格式如下：

> $N$ $M$ $A_1$ $A_2$ $\dots$ $A_N$ $B_1$ $B_2$ $\dots$ $B_M$

## 输出格式

输出共 $T$ 行，第 $t$ 行如果可以将 $A$ 变为 $B$ 则输出 `Yes`，否则输出 `No`。

## 样例

### 样例输入 #1

```text
3
3 7
0 1 1
0 1 0 1 1 0 1
2 4
0 1
0 1 0 1
3 4
0 0 0
0 0 0 1
```

### 样例输出 #1

```text
Yes
Yes
No
```

## 提示

### 样例解释 1

对于第一组测试数据，初始 $A=(0,1,1)$。  
首先选择 $i=2$，得到 $A = (0,1,0,0,1)$。  
接着选择 $i=3$，得到 $A = (0,1,0,1,1,0,1)$。

### 数据范围

- $1 \leq T \leq 10^5$
- $2 \leq N \leq M \leq 2 \times 10^5$
- $A_i, B_i \in \{0,1\}$
- 所有测试用例中 $N+M$ 的总和不超过 $4 \times 10^5$。
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：题解：AT_arc223_e [ARC223E] Yin-Yang Two Bits Insertion

- 作者：zt17（UID 677553）
- 发布时间：2026-07-01 15:40
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/1bm8nfjq

感觉场切这个题最难的部分在于你要快速做完 A～D 然后还有足够的时间来开这个题。

---

注意到两个东西：$a_i \oplus a_{i+1} = (1-a_i) \oplus (1-a_{i+1})$，$a_i \oplus (1-a_i) = 1$。

我们自然联想到把序列转换成 $a_i \leftarrow a_i \oplus a_{i-1}$，发现这个操作相当于选择一个位置 $1 < i \le n$，然后在 $a_i$ 左侧和右侧都插入一个 $1$。

那我们对 $A,B$ 序列做同样的转换后有最基本的要求 $a_1 = b_1$，而且两个序列中 $0$ 的个数应当相同。

那么我们判完 $i=1$ 后把第一个位置去掉，容易得到剩下的 $0$ 的个数也是相同的。我们可以用 $0$ 把两个序列划分成若干个全 $1$ 段，每次操作相当于选两个相邻的连续段让它们长度各加 $1$，或者选中一个长度非零段让它长度加 $2$。

考虑 dp 解决。设 $f_{i,j,0/1}$ 为已经处理了前 $i$ 段，第 $i$ 段还缺 $j$ 个，长度是否非零。

发现当一个段的长度非零了就可以不停地 $+2$，所以可以把状态优化成 $f_{i,0/1/2,0/1}$，表示第 $i$ 段不缺/缺奇数/缺偶数，然后就可以线性递推求解了。式子应该不难推，可以看代码。

不难吧！场上怎么没有想着做这个题呢 /ll

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef pair<int,ll> pii;
#define fi first
#define se second

const int N = 2e5+10;

int n,m;
int a[N],b[N];
int a1[N],b1[N];
int tota,totb;
bool f[N][3][2];

inline int get(int x) {return x?(x&1)?1:2:0;}

bool check()
{
    f[0][0][0] = 1;
    for(int i=1;i<=tota;i++)
    {
        for(int _:{0,1,2}) for(int __:{0,1}) f[i][_][__] = 0;
        if(a1[i] > b1[i]) return 0;
        int now = b1[i] - a1[i];
        f[i][get(now)][(a1[i]>0)?1:0] |= (f[i-1][0][0] | f[i-1][0][1] | f[i-1][2][1]);
        if(now >= 1) f[i][get(now-1)][1] |= (f[i-1][1][0] | f[i-1][1][1]);
        if(now >= 2) f[i][get(now-2)][1] |= (f[i-1][2][0] | f[i-1][2][1]);
    }
    return f[tota][0][0] | f[tota][0][1] | f[tota][2][1];
}
void solve()
{
    tota = totb = 0;
    cin >> n >> m;
    for(int i=1;i<=n;i++)
    {
        cin >> a[i];
    }
    for(int i=1;i<=m;i++)
    {
        cin >> b[i];
    }
    for(int i=n;i>=1;i--) a[i] ^= a[i-1];for(int i=m;i>=1;i--) b[i] ^= b[i-1];
    if(a[1] != b[1])
    {
        cout << "No\n";
        return;
    }
    int len=0;
    for(int i=2;i<=n;i++)
    {
        if(!a[i])
        {
            a1[++tota] = len;
            len=0;
        }
        else len++;
    }
    a1[++tota] = len;
    len=0;
    for(int i=2;i<=m;i++)
    {
        if(!b[i])
        {
            b1[++totb] = len;
            len=0;
        }
        else len++;
    }
    b1[++totb] = len;
    if(tota != totb || !check()) cout << "No\n";
    else cout << "Yes\n";
}

signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cout.tie(nullptr);
    int T;
    cin >> T;
    while(T--)
    {
        solve();
    }
    return 0;
}
```

---

### 题解 2：题解：AT_arc223_e [ARC223E] Yin-Yang Two Bits Insertion

- 作者：违规用户名968688（UID 968688）
- 发布时间：2026-11-24 16:53
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/99v5vuqp

### 题解

很好的一道题，感觉细节有点多。

首先，我们先列举一下各种情况，分别有 $1001$，$0110$，$1010$，$0101$。我们发现，前两种中，第 
$i$ 个数和第 $i+1$ 个数异或分别相等，均为 $101$，后两个同理，为 $111$。

所以我们考虑将数列转化成异或，对于 $2 \le i \le n$，均有 $a_i = a_{i-1} \oplus a_i$，此时题意就被我们转化成两种操作了。

下文所述 $a_i$，$b_i$ 均为转化过的数组。

先考虑判掉一些显然不合法的情况，如果 $a_1 \ne b_1$，显然不合法，因为前面找的规律，转化后只能加 $1$ 而不能加 $0$，所以，只有 $a_i$ 和 $b_i$ 零的个数相等时才合法。

因为 $0$ 的个数不会改变，所以我们考虑以 $0$ 分段去做，那么两个操作分别是在 $0$ 的两端各加一个 $1$，在 $1$ 两端加两个 $1$。

这个两个操作等价于，将第 $i$ 段与第 $i+1$ 段的长度加 $1$ 和将第 $i$ 段的长度加 $2$，且第二种操作的序列不能为空。

这个东西贪心不太好做，我们考虑 dp 来做。

先考虑暴力，设 $dp_{i,j,0/1}$ 表示前 $i$ 段，第 $i$ 段还有 $j$ 个 $1$ 需要填，第 $i$ 段长度是否为 $0$。最后一维是有必要的，因为第二个操作需要基于此去做。

这个时间复杂度是爆炸的，所以我们考虑去优化。

我们看看优化点在哪里，第一维和第三维很显然一定要枚举，所以我们在第二维下一些文章。

这时我们发现，对于第 $i$ 段，只要其不为空，那么我们其实会对其一直加 $2$，直到其加 $2$ 会超出范围或等于范围，所以说只分奇偶和为空的情况即可。

那我们有了一个新的状态 $dp_{i,0/1/2,0/1}$ 表示前 $i$ 段，第 $i$ 段缺 $0$ 个，奇数个或偶数个，第 $i$ 段长度是否为 $0$。

接下来考虑如何转移。

设第 $i$ 段的初始长度和目标长度分别为 $p_i,q_i$，令 $d_i=q_i-p_i$。如果有 $d_i<0$，直接输出 `No`，因为段长只会增加。

记 $g(x)$ 表示还要填 $x$ 个 $1$ 时的状态，$x$ 为零、奇数、正偶数时分别返回 $0,1,2$。

分讨右边那个 $0$ 选 $k$ 次后，本段能不能填完。

* $k=0$。如果已经填完，直接过，如果还差正偶数个，就得保证当前段非空，才能一直做 $+2$。
* $k=1$。原来必须还差奇数个。加进来一个 $1$ 后，段已经非空，剩下的两个两个加就行。
* $k=2$。原来必须还差正偶数个。加进来两个 $1$ 后，两个两个加即可。

如果当前段能填完，且 $k\le d_{i+1}$，那么就有

$$
dp_{i+1,g(d_{i+1}-k),[p_{i+1}+k>0]} = 1
$$

因为选这个 $0$ 时，下一段也会加上 $k$ 个 $1$。所以它现在的长度是 $p_{i+1}+k$，还要填 $d_{i+1}-k$ 个。

第一段左边没有 $0$，初始化就是 $dp_{1,g(d_1),[p_1>0]} = 1$。

答案就是 $dp_{s,0,0} \lor dp_{s,0,1} \lor dp_{s,2,1}$。

这题就做完了。

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
int a[200005],b[200005],c[200005],d[200005];
int len1[200005],len2[200005];
int g(int x)//缺多少 
{
	if(x==0) return 0;
	if(x%2==0) return 2;
	return 1; 
}
int main()
{
	int t;
	scanf("%d",&t);
	while(t--)
	{
		int n,m;
		scanf("%d%d",&n,&m);
		for(int i=1;i<=n;i++)
			scanf("%d",&a[i]);
		for(int i=1;i<=m;i++)
			scanf("%d",&b[i]);
		if((m-n)%2!=0)
		{
			puts("No");
			continue;
		}
		for(int i=2;i<=n;i++) c[i] = a[i]^a[i-1];
		for(int i=2;i<=m;i++) d[i] = b[i]^b[i-1];
		if(a[1]!=b[1]) puts("No");
		else
		{
			int cnt1 = 0,cnt2 = 0;
			for(int i=1;i<=n;i++) cnt1+=(c[i]==0);
			for(int i=1;i<=m;i++) cnt2+=(d[i]==0);
			if(cnt1!=cnt2)
			{
				puts("No");
				continue;
			}
			int s1 = 1,s2 = 1;
			len1[1] = 0;
			len2[1] = 0;
			for(int i=2;i<=n;i++)
			{
				if(c[i]==0) len1[++s1] = 0;
				else len1[s1]++;
			}
			for(int i=2;i<=m;i++)
			{
				if(d[i]==0) len2[++s2] = 0;
				else len2[s2]++;
			}
			bool flag = 1;
			for(int i=1;i<=s1;i++)
				if(len1[i]>len2[i])
					flag = 0;
			if(!flag)
			{
				puts("No");
				continue;
			} 
			bool f[3][2] = {};
			f[g(len2[1]-len1[1])][len1[1]>0] = 1;
			for(int i=1;i<s1;i++)
			{
				bool nxt[3][2] = {};
				int need = len2[i+1]-len1[i+1];
				if(f[0][0]||f[0][1]||f[2][1]) nxt[g(need)][len1[i+1]>0] = 1;
				if(need>=1&&(f[1][0]||f[1][1])) nxt[g(need-1)][1] = 1;
				if(need>=2&&(f[2][0]||f[2][1])) nxt[g(need-2)][1] = 1;
				for(int j=0;j<3;j++)
					for(int kk=0;kk<2;kk++)
						f[j][kk] = nxt[j][kk];
			}
			puts((f[0][0]||f[0][1]||f[2][1])?"Yes":"No");
		}
	}
}
```

本代码经过了一次 AI 调试，可能码风会丑一些，见谅。

---

### 题解 3：[ARC223E] Yin-Yang Two Bits Insertion 题解

- 作者：yqr123YQR（UID 554886）
- 发布时间：2026-06-29 10:43
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/q71rrv77

将原序列奇数位翻转，偶数位不变，则每次操作都是将相邻元素 $x,y$ 变为 $x,x,y,y$。这个操作不会改变连续段，而且每次操作要么将一个长度大于 $1$ 的连续段长度 $+2$，要么将相邻的两个连续段长度各自 $+1$。所以大体上只需要让初始序列的连续段和最终序列的对应连续段长度奇偶相同，且当前段长 $\leqslant$ 目标段长。

我们优先调整奇偶，从前往后扫，每次奇偶不同就将该段和右侧的段 $+1$；然后特殊处理段长为 $1$ 且目标段长 $>1$ 的段，设 $[l,r]$ 为极长的符合该条件的段的区间，我们想让这些段尽量内部消化。所以如果 $r-l+1$ 为偶，则内部两两匹配地 $+2$。

否则第一看内部从 $l+1$ 开始，每隔 $1$ 段地找有没有位置可以 $+4$，其他位置 $+2$；第二看 $l-1$ 能不能 $+2$；第三看 $r+1$ 能不能 $+2$；再不行就直接无解。

代码比较简单，没啥边界。

::::success[Code]
```cpp
constexpr int maxn = 2e5 + 5;
int n, m, a[maxn], b[maxn];
void solve()
{
	read(n, m);
	for(int i = 1; i <= n; i++) read(a[i]), a[i] ^= i & 1;
	for(int i = 1; i <= m; i++) read(b[i]), b[i] ^= i & 1;
	vector<pair<int, int> > va, vb;
	for(int i = 1, j = 1; i <= n; i = j)
	{
		while(j <= n && a[j] == a[i]) ++j;
		va.push_back({a[i], j - i});
	}
	for(int i = 1, j = 1; i <= m; i = j)
	{
		while(j <= m && b[j] == b[i]) ++j;
		vb.push_back({b[i], j - i});
	}
	#define no return void(puts("No"))
	if(va.size() != vb.size() || va[0].first != vb[0].first) no;
	n = va.size();
	for(int i = 0; i < n; i++)
	{
		if(va[i].second > vb[i].second) no;
		if(vb[i].second - va[i].second & 1)
		{
			if(i + 1 < n) ++va[i].second, ++va[i + 1].second;
			else no;
		}
	}
	for(int i = 0; i < n; i++)
		if(va[i].second == 1 && vb[i].second > 1)
		{
			int j = i;
			while(j < n && va[j].second == 1 && vb[j].second > 1) ++j;
			// printf("%d %d %d\n", i, j, va[i].second);
			if(j - i & 1)
			{
				bool f = 0;
				if(i && va[i - 1].second + 2 <= vb[i - 1].second)
					{f = 1; for(int ii = i - 1; ii < j; ii++) va[ii].second += 2;}
				if(!f && j - i > 1)
				{
					int pos = i + 1;
					while(pos < j && va[pos].second + 4 > vb[pos].second) pos += 2;	
					if(pos < j)
					{
						f = 1;
						for(int ii = i; ii < j; ii++) va[ii].second += 2;
						va[pos].second += 2;
					}
				}
				if(!f && j < n && va[j].second + 2 <= vb[j].second)
					{f = 1; for(int ii = i; ii <= j; ii++) va[ii].second += 2;}
				if(!f) no;
			}
			else for(int ii = i; ii < j; ii++) va[ii].second += 2;
			i = j - 1;
		}
	// for(int i = 0; i < n; i++) printf("%d ", va[i].second);
	// puts("");
	// for(int i = 0; i < n; i++) printf("%d ", vb[i].second);
	// puts("");
	for(int i = 0; i < n; i++) if(va[i].second > vb[i].second) no;
	puts("Yes");
}
int main()
{
	int T;
	read(T);
	while(T--) solve();
	return 0;
}
```
::::

---

### 题解 4：题解：AT_arc223_e [ARC223E] Yin-Yang Two Bits Insertion

- 作者：reinforest（UID 814556）
- 发布时间：2026-09-28 09:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6cy36gav

## AT_arc223_e Yin-Yang Two Bits Insertion

### 题意

给定长度为 $n$ 的 $0/1$ 序列 $A$ 以及长度为 $m$ 的 $0/1$ 序列 $B$，你可以在 $A$ 序列中执行若干次以下操作：

- 把 $01$ 之间插入 $10$；
- 把 $10$ 之间插入 $01$；
- 把 $11$ 之间插入 $00$；
- 把 $00$ 之间插入 $11$。

你需要判断能否把序列 $A$ 变成为序列 $B$。$1 \leq T \leq 10^5, 1 \leq N \leq M \leq 2 \times 10^5,1 \leq \sum N+M \leq 4 \times 10^5$。

### 题解

这四种操作有一种共性：考虑序列 $A$ 中全部的极长连续 $0/1$ 段，例如：

原本的序列 $A$ 是 $001010100011010011011$，我们可以把它划分成 $\textcolor{red}{0}\textcolor{orange}{0101010}\textcolor{yellow}{0}\textcolor{green}{01}\textcolor{lightblue}{1010}\textcolor{blue}{01}\textcolor{purple}{101}\textcolor{black}{1}$。

可以发现在同一个极长连续 $0/1$ 段中间插入两个字符，不会使得这个极长连续 $0/1$ 段分裂成两个，具体地：

1. $\cdots 0101 \cdots \rightarrow \cdots 01 \textcolor{red}{01} 01 \cdots$；
2. $\cdots 1010 \cdots \rightarrow \cdots 10 \textcolor{red}{10} 10 \cdots$；

同样的，在两个“极长连续段之间”插入两个数字，也不会增加或减少极长连续段个数，具体地：

1. $\cdots 10\,01 \cdots \rightarrow \cdots 10 \textcolor{red}{1\,1} 01 \cdots$；
2. $\cdots 01\,10 \cdots \rightarrow \cdots 01 \textcolor{red}{0 \, 0} 10 \cdots$；

这启示我们答案的必要条件：

1. 序列 $A$ 和 $B$ 的首尾字符相同；
2. 序列 $A$ 的极长 $01$ 连续段个数与 $B$ 相同；
3. 序列 $A$ 每一个极长 $01$ 连续段的长度都对应 $\leq$ $B$ 的每一个极长连续 $01$ 段的长度。

但是不够充分，我们可以把题目转化为：

1. 拿出 $A$ 的所有极长连续 $01$ 段，得到数组 $a_1,a_2,\cdots,a_k$ 表示所有极长连续 $01$ 段的段长；
2. 同理，$B$ 也可以拿出来所有的极长连续 $01$ 段得到数组 $b_1,b_2,\cdots,b_k$。

相当于每次可以选择一个 $i$，执行以下两种操作其一：

1. 如果 $a_i \neq 1$，我们可以令 $a_i \leftarrow a_i+2$；
2. 令 $a_i \leftarrow a_i+1$，$a_{i+1} \leftarrow a_{i+1}+1$。

需要判断是否存在一种操作使得序列 $a$ 完全与序列 $b$ 相同。

由于 $a_i \neq 1$ 的限制存在，导致我们不好贪心；但是可以发现，$2$ 操作不会在同一个地方操作超过 $2$ 次，所以可以设：

$f_{i,0/1/2}$ 表示考虑 $a_1,a_2,\cdots,a_{i-1}$ 这些数已经与 $b$ 相等，在 $a_i$ 这个数的左边使用了 $0/1/2$ 次 $2$ 操作是否合法。

转移，需要从 $f_{i-1,0/1/2}$ 转移到 $f_{i,0/1/2}$，设 $fr$ 为在 $a_{i-2},a_{i-1}$ 中使用了 $fr$ 次 $2$ 操作，$to$ 为在 $a_{i-1},a_i$ 中使用了 $to$ 次 $2$ 操作，需要保证：

- $a_{i-1}+fr+to \leq b_{i-1}$ 且与 $b_{i-1}$ 的奇偶性相同；
- 当 $a_{i-1}+fr+to=1$ 时，$b_{i-1}$ 必须与 $a_{i-1}+fr+to$ 相同。

如果这两个条件都满足，那么就可以转移了。

时间复杂度线性。

```cpp
#include<bits/stdc++.h>
using namespace std;
using ll=long long;
constexpr ll N=2e5+5;
ll n,m,a[N],b[N];
vector<ll> ta,tb;
bool dp[N][3];
void init(){
    for(int i=0;i<=max(n,m)+1;i++){
        a[i]=b[i]=0;
        dp[i][0]=dp[i][1]=dp[i][2]=0;
    }
    ta.clear();tb.clear();
}
bool solve(){
    cin>>n>>m;
    init();
    for(int i=1;i<=n;i++)cin>>a[i];
    for(int i=1;i<=m;i++)cin>>b[i];
    if(a[1]!=b[1] || a[n]!=b[m])return false;
    ta.push_back(0);tb.push_back(0);
    for(int i=1,j;i<=n;i=j){
        for(j=i+1;j<=n && a[j]!=a[j-1];j++);
        ta.push_back(j-i);
    }
    for(int i=1,j;i<=m;i=j){
        for(j=i+1;j<=m && b[j]!=b[j-1];j++);
        tb.push_back(j-i);
    }
    if(ta.size()!=tb.size())return false;
    ll l=ta.size();
    for(int i=0;i<l;i++)if(ta[i]>tb[i])return false;
    dp[0][0]=1;
    for(int i=1;i<l;i++){
        for(int fr=0;fr<3;fr++){
            if(!dp[i-1][fr])continue;
            for(int to=0;to<3;to++){
                //无法转移的情况
                if(ta[i-1]+fr+to>tb[i-1] || (tb[i-1]-(ta[i-1]+fr+to))&1)continue;
                if(ta[i-1]+fr+to==1 && tb[i-1]>1)continue;
                dp[i][to]|=dp[i-1][fr];
            }
        }
    }
    bool flg=false;
    for(int lst=0;lst<3;lst++){
        if(ta[l-1]+lst==1 && tb[l-1]>1)continue;
        if(ta[l-1]+lst>tb[l-1] || (tb[l-1]-(ta[l-1]+lst))&1)continue;
        flg|=dp[l-1][lst];
    }
    return flg;
}
int main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    ll Test;
    cin>>Test;
    while(Test--){
        if(solve()){
            cout<<"Yes\n";
        }else{
            cout<<"No\n";
        }
    }
    return 0;
}
```

---

### 题解 5：[ARC223E] Yin-Yang Two Bits Insertion

- 作者：vanyou（UID 1018660）
- 发布时间：2026-09-03 20:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/f7qn5ifp

$A$ 中的每个元素一定会按顺序匹配 $B$ 的一些位置，假设匹配的位置已经固定了，就是要判断 $A$ 两个相邻的数能不能构造出来在 $B$ 中对应差的数。比如说 $A=(0,0,0,0)$ 且 $B=(0,1,0,0,1,0,1,1,0,0)$，可以如下匹配，并构造出合法解。

```
A 0         0     0 0 
B 0 1 0 0 1 0 1 1 0 0 
```

不同相邻对之间是独立的，不妨手玩一下两个数操作。

两个数不同，比如是 $(0,1)$，显然的是你随便操作这个序列一定是 $01$ 交替的。

两个数相同，比如是 $(0,0)$，多操作几次，可以发现序列一定呈现 $(0,1,0,1 \dots,0,0 \dots 1,0,1,0)$ 的样子即序列只会有一对相邻的数是相同的。

假定我们确定了 $A_i$ 匹配的位置，考虑去找 $A_{i+1}$ 匹配的位置，设 $f_{i,j}$ 表示考虑了前 $i$ 个数 $A_i$ 匹配了 $B_j$，暴力维护就可以做到 $O(nm)$。

考虑优化，假设将 $A_i$ 匹配 $B_j$ 是合法的，且 $(B_j,B_{j+1},B_{j+2})$ 的数值跟 $(A_i,A_i \oplus 1,A_i)$ 相同，那么大部分情况下 $A_i$ 匹配 $B_{j+2}$ 也是合法的，唯一一种情况是 $A_{i-1} = A_i$ 且它们在 $B$ 上匹配的位置也是相邻的。

$A_i$ 所有可以合法匹配的位置一定是在 $+2$ 的意义下是连续的，如果不连续，那么没有连续的那个位置一定是两个相邻的相同的数，这一定不会满足前面合法的要求。

假设上述情况合法称作**可拓展**，我们找到每个数最早可拓展的位置，就可以知道每个数合法的区间，这意味着我们只需记录 $f_{i,0/1}$ 表示 $A_i$ 最早的是否可以拓展的合法匹配位置，每次转移贪心转移即可。

时间复杂度 $O(n)$。

```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
int rd(){int x=0;char ch=getchar();while(!isdigit(ch)) ch=getchar();while(isdigit(ch)) x=(x<<1)+(x<<3)+(ch^48),ch=getchar();return x;}
const int N=2e5+10;
int n,m,a[N],b[N],nxt[N],f[N][2];

void ckmin(int &x,int y){x=x<y?x:y;}

void solve(){
	n=rd(),m=rd();
	for(int i=1;i<=n;i++) a[i]=rd();
	for(int i=1;i<=m;i++) b[i]=rd();
	if(((m-n)&1)||a[1]!=b[1]||a[n]!=b[m]) return puts("No"),void();
	for(int i=1;i<=m;i++){
		nxt[i]=m+1;
		if(i<m&&b[i]==b[i+1]) nxt[i]=i;
	}
	for(int i=m-1;i;i--) nxt[i]=min(nxt[i],nxt[i+1]);
	for(int i=1;i<=n;i++) f[i][0]=f[i][1]=m+1;
	f[1][0]=1;
	for(int i=2;i<=n;i++) for(int fl:{0,1}) if(f[i-1][fl]<m){
		int p=f[i-1][fl];
		if((a[i]==a[i-1])==(b[p]==b[p+1])){
			ckmin(f[i][a[i]!=a[i-1]],p+1);
			continue;
		}
		if(a[i]!=a[i-1]) continue;
		p=nxt[p]+1;
		if(p>m) continue;
		if(b[p]==a[i]&&fl) ckmin(f[i][0],p);
		if(b[p]==b[p+1]) continue;
		p++;
		if(p>m) continue;
		if(b[p]!=a[i]){
			if(b[p]==b[p+1]) continue;
			p++;
			if(p>m) continue;
		}
		ckmin(f[i][1],p);
	}
	if(f[n][0]==m) return puts("Yes"),void();
	int p=f[n][1];
	if(p>m) return puts("No"),void();
	for(int i=p;i<m;i++) if(b[i]==b[i+1]) return puts("No"),void();
	puts("Yes");
}

signed main(){
	int t=rd();
	while(t--) solve();
	return 0;
}
```

---

### 题解 6：题解：AT_arc223_e [ARC223E] Yin-Yang Two Bits Insertion

- 作者：NanakoCodamorTulip（UID 803885）
- 发布时间：2026-08-25 20:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/d3p7uke0

考虑 $a_i=A_i\oplus A_{i-1}$，那么操作可以转化为：\
$1\to 111$，$0\to 101$，注意是在 $a$ 数组上的。\
同理转化一下 $B$ 为 $b$。\
可以得到：$A_1\neq B_1$，$A_n\neq B_m$，$a,b$ 中 $0$ 的数量不一样，无解。\
容易发现，$0$ 把序列分成若干段，考虑每段：

- 可以和相邻段一起增加一个 $1$。
- 若不为空，可自己增加两个 $1$。

考虑记录段的长度，$a,b$ 的段数量一定一样。\
注意到操作一一旦超过 $3$ 次一定可以转化两次为对两段分别执行操作三，是 $3$ 的原因是可能有长 $0$ 的段。\
设 $f(i,j)$ 为 $i$ 以前的段满足条件，第 $i$ 段在和前一段一起执行了 $j$ 次操作一，存的是该状态能否达到。\
转移是简单且恶心的，方程直接放代码吧，以下 $p,q$ 存的是 $a,b$ 段长序列。
```cpp
f[0][0]=true;
for(int i=0;i<=(int)p.size()-2;i++){
	if(p[i]==0&&f[i][0]){//p[i]=0,f[i][0]的转移
		if(q[i]==0)f[i+1][0]=true;
		for(int k=1;k<=2;k++){
			if(q[i]-p[i]-k<0)continue;
			if((q[i]-p[i]-k)&1)continue;
			if(q[i+1]-p[i+1]-k<0)continue;
			f[i+1][k]=true;
		}
	}
	for(int j=(p[i]==0);j<=2;j++){//被上一位加了 j
		if(!f[i][j])continue;
		for(int k=0;k<=2;k++){//和下一位加多少
			if(q[i]-p[i]-j-k<0)continue;
			if((q[i]-p[i]-j-k)&1)continue;
			if(q[i+1]-p[i+1]-k<0)continue;
			f[i+1][k]=true;
		}
	}
}
```
时间复杂度显然是 $O(\sum n+\sum m)$，转移循环是常数次的。
Code：
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+50;
int t,n,m,a[N],b[N];
bool solve(){
	scanf("%d%d",&n,&m);
	for(int i=1;i<=n;i++){
		scanf("%d",&a[i]);
	}
	for(int i=1;i<=m;i++){
		scanf("%d",&b[i]);
	}
	if(a[1]!=b[1]||a[n]!=b[m]){
		return false;
	}
	vector<int>p,q;
	for(int i=2;i<=n;i++){
		if((a[i-1]^a[i])==0){
			p.push_back(i);
		}
	}
	for(int i=2;i<=m;i++){
		if((b[i-1]^b[i])==0){
			q.push_back(i);
		}
	}
	if(p.size()!=q.size()){
		return false;
	}
	if(p.size()==0){
		return !((m-n)&1);
	}
	p.push_back(n-p[(int)p.size()-1]);
	q.push_back(m-q[(int)q.size()-1]);
	for(int i=(int)p.size()-2;i>=1;i--){
		p[i]=p[i]-p[i-1]-1;
	}
	for(int i=(int)q.size()-2;i>=1;i--){
		q[i]=q[i]-q[i-1]-1;
	}
	p[0]-=2,q[0]-=2;
	for(int i=0;i<(int)p.size();i++){
		if(q[i]<p[i])return false;
	}
	vector<vector<int>>f(p.size());
	for(int i=0;i<(int)p.size();i++){
		f[i].resize(3);
	}
	f[0][0]=true;//该状态是否可及
	for(int i=0;i<=(int)p.size()-2;i++){
		if(p[i]==0&&f[i][0]){//p[i]=0,f[i][0]的转移
			if(q[i]==0)f[i+1][0]=true;
			for(int k=1;k<=2;k++){
				if(q[i]-p[i]-k<0)continue;
				if((q[i]-p[i]-k)&1)continue;
				if(q[i+1]-p[i+1]-k<0)continue;
				f[i+1][k]=true;
			}
		}
		for(int j=(p[i]==0);j<=2;j++){//被上一位加了 j
			if(!f[i][j])continue;
			for(int k=0;k<=2;k++){//和下一位加多少
				if(q[i]-p[i]-j-k<0)continue;
				if((q[i]-p[i]-j-k)&1)continue;
				if(q[i+1]-p[i+1]-k<0)continue;
				f[i+1][k]=true;
			}
		}
	}
	int lst=(int)p.size()-1;
	if(p[lst]==0&&q[lst]==0&&f[lst][0]){
		return true;
	}
	for(int i=(p[lst]==0);i<=2;i++){
		if(!f[lst][i])continue;
		if((p[lst]-q[lst]-i)&1)continue;
		return true;
	}
	return false;
}
int main(){
	scanf("%d",&t);
	while(t--){
		if(solve()){
			printf("Yes\n");
		}else{
			printf("No\n");
		}
	}
}
```

---

### 题解 7：题解：AT_arc223_e [ARC223E] Yin-Yang Two Bits Insertion

- 作者：ZYStream（UID 1419923）
- 发布时间：2026-08-13 23:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xkjzrcm3

题目问是否能通过若干次在 $A$ 中插入两个与插入位置两侧相反的值使得 $A=B$，考虑插入后什么东西没有变或是什么东西是一定的。令 $c_i=A_i \oplus A_{i+1},d_i=B_i \oplus B_{i+1}$，一次操作后 $c_i$ 变成 $(1,c_i,1)$。问最终是否能使 $c=d$ 且 $A_1=B_1$。注意到 $0$ 的数量始终不变，因此若两数组 $0$ 的数量不一样一定不行。我们根据 $0$ 的位置分段，令新数组 $x_i$ 和 $y_i$，$x_i$ 表示 $c$ 数组中第 $i-1$ 个 $0$ 与第 $i$ 个 $0$ 之间 $1$ 的个数。$y_i$ 同样表示 $d_i$ 的分段数组。     
例如（下标从 $1$ 开始）：

$$
[c_1,c_2,c_3,c_4,c_5,c_6,c_7]=[1,0,0,1,1,0,1]
$$

则：

$$
[x_1,x_2,x_3,x_4]=[1,0,2,1]
$$

因此有操作一：$x_i \gets x_i+2 \quad (x_i > 0)$，操作二：$(x_i,x_{i+1}) \gets (x_i+1,x_{i+1}+1)$。    
注意到对于同一位置，操作二执行 $0,1,2$ 次是有意义的，之后则都可以用操作一替代。
因此题目最终转化成了：对数组 $x$ 执行若干次操作二，使得 $0 < x_i \le y_i$ 且 $x_i \equiv y_i \pmod{2}$，或者 $x_i=y_i=0$。    

令 $dp_{i,j}$ 表示处理到了 $x_{i}$，并在位置 $i$ 执行了 $j$ 次操作二，此时是否合法，$j \in \{ 0,1,2\}$，有如下转移：
$$
dp_{i,j} = \bigvee_{k \in \{ 0,1,2 \} } dp_{i-1,k} \wedge \operatorname{jud}_{i,j,k}
$$
当满足如下时，$\operatorname{jud}_{i,j,k}=1$，否则 $\operatorname{jud}_{i,j,k}=0$。 
$$
\begin{cases}
x_i + j + k \le y_i \\
x_i + j + k \equiv y_i \pmod 2 \\
x_i + j + k > 0 \ \lor\ y_i = 0
\end{cases}
$$    
时间复杂度是 $O(n)$ 的。


::::info[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;

typedef long long ll;
const int N=2e5+5;
int a[N],b[N];
int x[N],y[N];
bool dp[N][3];
int T,n,m;

int main(){
    scanf("%d",&T);
    while (T--){
        scanf("%d%d",&n,&m);
        for (int i=1;i<=n;i++) scanf("%d",&a[i]);
        for (int i=1;i<=m;i++) scanf("%d",&b[i]);
        int p=1,q=1,cnt=0;
        for (int i=1;i<n;i++){
            if (a[i]^a[i+1]) cnt++;
            else x[p++]=cnt,cnt=0;
        }
        x[p]=cnt,cnt=0;
        for (int i=1;i<m;i++){
            if (b[i]^b[i+1]) cnt++;
            else y[q++]=cnt,cnt=0;
        }
        y[q]=cnt;
        if (a[1]!=b[1]||p!=q){
            printf("No\n");
            continue;
        }
        for (int i=0;i<=p;i++){
            for (int j=0;j<3;j++) dp[i][j]=0;
        }
        dp[0][0]=1;
        for (int i=1;i<=p;i++){
            for (int j=0;j<3;j++){
                if (i==p&&j) continue;
                for (int k=0;k<3;k++){
                    if (!dp[i-1][k]) continue;
                    int v=x[i]+j+k;
                    if (v>y[i]) continue;
                    if ((v&1)!=(y[i]&1)) continue;
                    if (!v&&y[i]) continue;
                    dp[i][j]=1;
                }
            }
        }
        if (dp[p][0]) puts("Yes");
        else puts("No");
    }
    return 0;
}
```
::::

---

### 题解 8：题解：AT_arc223_e [ARC223E] Yin-Yang Two Bits Insertion

- 作者：LiaoYF（UID 633466）
- 发布时间：2026-07-15 13:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xi48yu8p

## 做法

下面是从在 $B$ 中删去的视角考虑的。

操作相当于：

- $1001 \to 11$
- $0110 \to 00$
- $1010 \to 10$
- $0101 \to 01$。

首先，考虑将两个串的奇数位反转，可以极大便利接下来的观察，由于操作都是删去连续的两个，于是操作的位置后面的部分的奇偶性不会发生变化，即不影响其它位置。

那么，现在操作变成了：

- $0011 \to 01$
- $1100 \to 10$
- $0000 \to 00$
- $1111 \to 11$。

我们从连续段长度的视角考虑这个问题。发现，操作相当于：

- 操作 $1$：将两个相邻的长度 $\geq 1$ 的连续段长度同时减 $1$。
- 操作 $2$：将一个长度 $\geq 4$ 的连续段长度减 $2$。

先判掉 $n,m$ 奇偶性不同的情况，以及 $A_1\neq B_1$ 的情况。预处理出两个串的连续段长度，是两个整数序列。这两个序列的长度并不会发生变化，于是再判掉长度不同的情况。我们只要研究这两个序列。

我们考虑先进行操作 $2$，再进行操作 $1$（因为对于一个解我们总可以把操作 $2$ 调整到前面，所以这样不会影响结果）。那么，只用操作 $1$ 有解需要满足何种条件？

长度 $\geq 1$ 才能操作这一点，并不会影响答案，因为我们不可能把它减到 $0$。假设我们可以对相邻两项加上 $1$ 的话，那么充要条件就是奇数位之和等于偶数位之和。这一点可以通过递推计算每个点的操作次数证明（或者必要性是因为每次都是给一个奇数位一个偶数位操作，充分性的话因为它只少了一个自由度，而我们刚好是一个限制条件）。

那么我们现在是只能减不能加的，考虑递推计算每个点的操作次数，第 $i$ 个点的为 $a_i-a_{i-1}+a_{i-2}-\dots \pm a_1$（即从 $i$ 开始每往前一位反转一次符号，这里的 $a$ 意思是想要拼出的数组）。那么我们要求这个东西 $\geq 0$。这即是充要条件。

回到原问题。考虑计算出每个位置能进行多少次 $2$ 操作，$2$ 操作次数设为 $t_i$，最大 $2$ 操作次数记为 $w_i$，$a_i-a_{i-1}+a_{i-2}-\dots \pm a_1$ 这个式子记为 $x_i$。结合上面的条件，稍微变形一下，我们相当于有这样的不等式组：

- $t_i \leq w_i$
- $t_1-t_2+\dots+t_i \leq x_i$（对于 $i$ 是奇数）
- $t_1-t_2+\dots-t_i \geq -x_i$（对于 $i$ 是偶数）

（注意不要将相邻两个式子相加，那个没法反着推回来）

那么这可以看成是对于序列 $t_1,-t_2,t_3,\dots$ 的前缀和的限制。

由于 $t$ 是在 $[0,w_i]$ 中任取的偶数，因此前缀和的取值是一个区间中所有的偶数。可以维护前缀和的可行范围 $[L,R]$，判断是否能满足要求。

## 代码

```cpp
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned long long
#define pii pair<int,int>
#define fi first
#define se second
#define i128 __int128
#define ALL(x) x.begin(),x.end()
#define popcount(x) __builtin_popcountll(x)
#ifdef LOCAL
#include "debug.h"
#else
#define debug(...) 42
#endif
using namespace std;
const ll INF=1e18;
const int N=200005;
const int MOD1=1e9+7,MOD2=998244353;
const int MOD=MOD1;
int n,m;
string a,b;
vector<int> calc(string s){
    vector<int> res;
    int cnt=0;
    for(int i=0;i<s.size();i++){
        if(i!=0&&s[i]!=s[i-1]){
            res.push_back(cnt);
            cnt=1;
        }else{
            cnt++;
        }
    }
    res.push_back(cnt);
    return res;
}
void solve_(){
    cin>>n>>m;
    a.clear();
    b.clear();
    for(int i=1;i<=n;i++){
        char c;
        cin>>c;
        a.push_back(c);
    }
    for(int i=1;i<=m;i++){
        char c;
        cin>>c;
        b.push_back(c);
    }
    if((n-m)%2){
        cout<<"No\n";
        return;
    }
    for(int i=0;i<a.size();i++){
        if(i%2==0){
            a[i]=(a[i]=='0'?'1':'0');
        }
    }
    for(int i=0;i<b.size();i++){
        if(i%2==0){
            b[i]=(b[i]=='0'?'1':'0');
        }
    }
    if(a[0]!=b[0]){
        cout<<"No\n";
        return;
    }
    vector<int> veca=calc(a),vecb=calc(b);
    if(veca.size()!=vecb.size()){
        cout<<"No\n";
        return;
    }
    for(int i=0;i<veca.size();i++){
        if(veca[i]>vecb[i]){
            cout<<"No\n";
            return;
        }
    }
    int d=0;
    for(int i=0;i<veca.size();i++){
        if(i%2==0){
            d+=(vecb[i]-veca[i]);
        }else{
            d-=(vecb[i]-veca[i]);
        }
    }
    int x=0;
    int l=0,r=0;//前缀和范围
    for(int i=0;i<veca.size();i++){
        x=-x;
        x+=(vecb[i]-veca[i]);
        int t=vecb[i]-max(2,veca[i]);
        t-=(t%2);
        if(i%2==0){
            r+=t;
            r=min(r,x);
            if(r%2)r--;
        }else{
            l-=t;
            l=max(l,-x);
            if(l%2)l++;
        }
        if(l>r){
            cout<<"No\n";
            return;
        }
    }
    if(d-l>=0&&d-r<=0){
        cout<<"Yes\n";
    }else{
        cout<<"No\n";
    }
}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    int testcase,multitest=1;
    if(multitest)cin>>testcase;
    else testcase=1;
    while(testcase--){
        solve_();
    }
    return 0;
}
```

有一些地方容易写错，放一组数据：

```
10
5 11
0 1 1 1 1
0 1 0 1 1 0 0 1 1 1 1

1 3
1 
1 0 0 

3 5
0 0 0 
0 0 0 1 0 

5 9
0 1 1 0 0 
1 0 0 1 0 1 0 1 1 

5 7 
0 0 1 1 1
0 0 1 0 0 1 1

9 13 
0 0 1 1 0 1 1 1 0 
0 0 1 0 1 1 0 1 0 0 1 1 0 

5 15 
1 1 0 0 0 
1 0 1 1 0 1 0 1 0 1 0 0 0 1 0

6 14 
1 1 1 1 0 0
1 1 1 0 0 1 0 1 0 1 0 1 1 0

9 15
0 0 0 1 1 0 0 1 1
0 0 1 1 0 1 0 0 1 1 0 1 1 0 1

8 14
1 0 0 0 1 1 0 0 
1 0 1 0 0 1 1 0 0 1 0 1 1 0 
```


```
No
No
No
No
Yes
Yes
No
Yes
No
No

```

---

### 题解 9：题解：AT_arc223_e [ARC223E] Yin-Yang Two Bits Insertion

- 作者：_Kenma_（UID 750163）
- 发布时间：2026-07-03 19:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9aspvxd0

首先差分一下，然后操作相当于往任意字符两边插入两个 $1$。

那么首先要求 $0$ 的数量是相同的，然后用 $0$ 分割连续 $1$ 段，我们可以用每段里 $1$ 的个数去刻画一个序列。

然后如果在 $0$ 两边操作可以改变相邻连续段的奇偶性，DP $f_{i,0/1/2}$ 表示考虑前 $i$ 个位置，操作 $(i,i+1)$ 的次数为 $0/1/2$，是否合法，转移复杂度为 $O(n)$。

代码没写。

---

### 题解 10：AT_arc223_e [ARC223E] Yin-Yang Two Bits Insertion 题解

- 作者：zrl123456（UID 1115784）
- 发布时间：2026-07-01 19:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0y839c6c

:::::success[Hint 1]
直接做不太好做，我们考虑这个序列的前缀和序列、差分序列等，然后观察有哪些量是不变的，考虑以其分段，然后转化成长度序列。
:::::
:::::success[Hint 2]
观察到对长度序列相邻位置同时加 $1$ 不会做太多次，知道这一点后考虑使用 DP 解决这个问题。
:::::
#### 对应 Hint 1：  
直接做不太好做，我们考虑这个序列的前缀和或差分序列，然而这两个似乎都不太合适。

由于这个是 01 序列我们可以考虑到异或差分序列，令 $a'_i=a_i\oplus a_{i+1},b'_i=b_i\oplus b_{i+1}$（我们注意到这样 $a'$ 和 $b'$ 完全相同不一定就代表 $a$ 和 $b$ 完全相同，但是我们观察到 $a_1$ 一定不会改变，判掉 $a_1\ne b_1$ 的情况就等价了），那么我们有：
- 当 $a_i=a_{i+1}$ 时，那么我们会从里面塞入两个相同的数字，那么对于 $a'$ 序列，相当于我们将一个 $0$ 换成了 $1,0,1$。
- 当 $a_i\ne a_{i+1}$，那么我们会从里面塞入两个不同的数字，那么对于 $a'$ 序列，相当于我们将一个 $1$ 换成了 $1,1,1$。

观察其中一直不变的因素，我们发现整个序列 $0$ 的数量是一直不变的（那么我们可以先判断掉数量不同的情况），这启发我们根据 $0$ 的位置分成若干个极长的 $1$ 的连续段，这时就等价成为两个长度序列。

那么我们观察到上面两种操作就分别等价于：
- 选择连续两个数，将它们同时加 $1$。
- 选择一个非 $0$ 的数，将它加 $2$。

我们考虑解决这个问题。
#### 对应 Hint 2：  
我们感受到第一种操作不会做太多次，事实上，如果我们对连续两个数做了三次操作那么我们可以将后两次操作替换成对这两个位置分别加 $2$，那么对于连续两个数我们最多会进行第一种操作两次。

我们考虑设出 DP 状态，设 $f_{i,0/1/2}$ 表示考虑完长度数组的第 $i$ 组连续数字且在这组连续数字上我们操作了 $0/1/2$ 次第一种操作是否可行，转移是较为平凡的，具体细节见代码。

这样我们就做完了这道题。  
时空复杂度均为 $\Theta(m)$。  

:::::success[code]
```cpp
#include<bits/stdc++.h>
#define inl inline
#define int long long
#define lll __int128
#define fst ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
#define rep(i,x,y) for(int i=x;i<=(y);++i) 
#define per(i,x,y) for(int i=x;i>=(y);--i)
#define rpr(i,x,y,z) for(int i=x;i<=(y);i+=z)
#define epe(i,x,y,z) for(int i=x;i>=(y);i-=z)
#define repe(i,x,y) for(i=x;i<=(y);++i) 
#define endl '\n'
#define INF 1e16
#define pb push_back
#define pob pop_back
#define pf push_front
#define pof pop_front 
#define fi first
#define se second
#define lcm(x,y) x/__gcd(x,y)*y
#define ull unsigned long long
#define prr make_pair
#define pii pair<int,int> 
#define gt(s) getline(cin,s)
#define at(x,y) for(const auto &x:y)
#define ff fflush(stdout)
#define mt(x,y) memset(x,y,sizeof(x))
#define idg isdigit
#define fp(s) string ssss=s;freopen((ssss+".in").c_str(),"r",stdin);freopen((ssss+\
".out").c_str(),"w",stdout);
#define sstr stringstream 
#define all(x) x.begin(),x.end()
#define mcy(a,b) memcpy(a,b,sizeof(b))
#define ui unsigned
#define si signed
#define eb emplace_back
#define pff(x) ((x)*(x))
#define eush emplace
#define double long double
#define pdi pair<double,int>
#ifdef __unix__
#define gc getchar_unlocked
#else
#define gc _getchar_nolock
#endif
#ifdef __unix__
#define pc putchar_unlocked
#else
#define pc _putchar_nolock
#endif
using namespace std;
const int N=2e5+5;
int a[N],b[N],idxa[N],idxb[N],lena[N],lenb[N];
bool f[N][5];
inl bool check(int x,int y){
	if(x>y||(y-x&1)||!x&&x!=y) return 0;
	return 1;
}
inl void solve(){
	int n,m,cnta=0,cntb=0;
	cin>>n>>m;
	rep(i,1,n) cin>>a[i];
	rep(i,1,m) cin>>b[i];
	if((m-n&1)||a[1]!=b[1]){
		cout<<"No"<<endl;
		return;
	}
	rep(i,1,n-1) a[i]^=a[i+1];
	rep(i,1,m-1) b[i]^=b[i+1];
	rep(i,1,n-1)
		if(!a[i]) idxa[++cnta]=i;
	rep(i,1,m-1)
		if(!b[i]) idxb[++cntb]=i;
	if(cnta!=cntb){
		cout<<"No"<<endl;
		return;
	}
	if(!cnta){
		cout<<"Yes"<<endl;
		return;
	}
	idxa[0]=idxb[0]=0;
	idxa[cnta+1]=n;
	idxb[cntb+1]=m;
	rep(i,0,cnta) lena[i]=idxa[i+1]-idxa[i]-1;
	rep(i,0,cntb) lenb[i]=idxb[i+1]-idxb[i]-1;
//	rep(i,0,cnta) cout<<lena[i]<<' ';
//	cout<<endl;
//	rep(i,0,cntb) cout<<lenb[i]<<' ';
//	cout<<endl;
	rep(i,0,cnta)
		rep(j,0,2) f[i][j]=0;
	rep(i,0,2) f[1][i]=check(lena[0]+i,lenb[0]);
	rep(i,2,cnta)
		rep(j,0,2)
			if(f[i-1][j])
				rep(k,0,2)
					if(check(lena[i-1]+j+k,lenb[i-1])) f[i][k]=1; 
//	rep(i,1,cnta){
//		rep(j,0,2) cout<<f[i][j]<<' ';
//		cout<<endl;
//	}
	rep(i,0,2)
		if(check(lena[cnta]+i,lenb[cnta])&&f[cnta][i]){
			cout<<"Yes"<<endl;
			return;
		}
	cout<<"No"<<endl;
}
signed main(){
	fst;
	int t;
	cin>>t;
	while(t--) solve();
	return 'T'^'0'^'m'^'l'^'e';
} 
/*
1
3 7
0 1 1
0 1 0 1 1 0 1
*/
```
:::::

---

