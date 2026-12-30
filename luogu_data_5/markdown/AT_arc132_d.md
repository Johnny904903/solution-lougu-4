# AT_arc132_d [ARC132D] Between Two Binary Strings

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc132_d

## 题目描述

我们将一个字符串的**美丽度**定义为该字符串中相邻且相同的 $2$ 个字符的位置数。例如，`00011` 的美丽度为 $3$，`10101` 的美丽度为 $0$。

记 $S_{n,m}$ 为由 $n$ 个字符 `0` 和 $m$ 个字符 `1` 组成的、长度为 $n+m$ 的所有字符串的集合。

对于 $s_1, s_2 \in S_{n,m}$，定义 $s_1$ 和 $s_2$ 的**距离** $d(s_1, s_2)$ 为：将字符串 $s_1$ 通过若干次相邻两个字符交换操作变换为字符串 $s_2$ 所需的最小操作次数。

此外，对于 $s_1, s_2, s_3 \in S_{n,m}$，若满足 $d(s_1, s_3) = d(s_1, s_2) + d(s_2, s_3)$，则称 $s_2$ **在 $s_1$ 和 $s_3$ 之间**。

给定 $s, t \in S_{n,m}$，请输出在 $s$ 和 $t$ 之间的字符串的美丽度的最大值。

## 输入格式

输入从标准输入中按以下格式给出。

> $n$ $m$ $s$ $t$

## 输出格式

请输出在 $s$ 和 $t$ 之间的字符串的美丽度的最大值。

## 样例

### 样例输入 #1

```text
2 3
10110
01101
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
4 2
000011
110000
```

### 样例输出 #2

```text
4
```

### 样例输入 #3

```text
12 26
01110111101110111101001101111010110110
10011110111011011001111011111101001110
```

### 样例输出 #3

```text
22
```

## 提示

## 限制条件

- $2 \leq n + m \leq 3 \times 10^5$
- $0 \leq n, m$
- $s, t$ 是由 $n$ 个 `0` 和 $m$ 个 `1` 组成的、长度为 $n+m$ 的字符串

## 样例解释 1

`10110` 和 `01101` 的距离为 $2$，它们之间的字符串有：`10110`、`01110`、`01101`、`10101`。它们的美丽度分别为 $1, 2, 1, 0$，因此答案为 $2$。

## 样例解释 2

`000011` 和 `110000` 的距离为 $8$。美丽度最大的字符串是 `000011` 和 `110000`，答案为 $4$。

由 ChatGPT 4.1 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解 [ARC132D] Between Two Binary Strings

- 作者：cjh20090318（UID 577880）
- 发布时间：2024-08-29 16:58
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/jp4qk641

## 题意

参见[题意翻译](https://www.luogu.com.cn/problem/AT_arc132_d)。

## 分析

对于在 $s_1$ 和 $s_2$ 之间的字符串 $s_3$，那么 $s_3$ 的第 $i$ 个 $1$ 的位置一定在 $s_1$ 和 $s_2$ 的第 $i$ 个 $1$ 的位置之间。

为了使答案最大，就要尽量让相同的数字挨在一起。

很容易证明每一个 $1$ 的可选区间一定不会存在包含关系，所以依次考虑每一个区间，将 $1$ 放在区间尽量靠后的位置。

有一种特殊的情况：

```
111100
011110
```

根据刚刚的贪心策略得到的答案 `011110` 是不优的，因为将两个 $0$ 分开了，所以我们再尝试一种情况，将第一个区间放在最靠前的位置。

两种情况答案取最大值即可，时间复杂度 $O(n+m)$。

## 代码

```cpp
//the code is from chenjh
#include<cstdio>
#include<cstring>
#include<algorithm>
#define MAXN 300003
using namespace std;
int n,m,e;
char s[MAXN],t[MAXN];
struct SEG{
	int l,r;
	bool operator < (const SEG&B)const{return l<B.l;}
}a[MAXN];
bool p[MAXN];
int f(const bool op){
	memset(p+1,0,e);
	int w=0,ret=0;
	for(int i=1;i<=m;i++,++w) p[w=a[i].l>w?op&&i==1?a[i].l:a[i].r:w]=1;//位置不在当前区间内，就重新选择放在右端点。
	for(int i=2;i<=e;i++) ret+=p[i]==p[i-1];//统计答案。
	return ret;
}
int main(){
	scanf("%d%d %s %s",&n,&m,s+1,t+1),e=n+m;
	int t1=0,t2=0;
	for(int i=1;i<=e;i++){
		if(s[i]=='1') a[++t1].l=i;//统计 1 出现的位置。
		if(t[i]=='1') a[++t2].r=i;
	}
	for(int i=1;i<=m;i++)if(a[i].l>a[i].r) swap(a[i].l,a[i].r);
	printf("%d\n",max(f(0),f(1)));//求两种答案最大值。
	return 0;
}
```

---

### 题解 2：题解：【ARC132D】 Between Two Binary Strings

- 作者：iyaang（UID 739297）
- 发布时间：2022-11-24 07:45
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/wabkstz4

[更不好的阅读体验](https://www.cnblogs.com/LittleTwoawa/p/16919689.html)

[题目链接](https://www.luogu.com.cn/problem/AT_arc132_d)

首先我们记要寻找的“位于 $s$ 和 $t$ 之间的字符串”为 $c$ 串，$s$ 串中的第 $i$ 个 $1$ 位置为 $cnts_i$，$t$ 串中的第 $i$ 个 $1$ 位置为 $cntt_i$，$c$ 串中的第 $i$ 个 $1$ 位置为 $cntc_i$，根据定义这个 $c$ 串需要满足 $\min(cnts_i,cntt_i) \le cntc_i \le \max(cnts_i,cntt_i)$。

容易想到我们要使答案尽可能大，就要尽可能多的让相同的数字凑在一起。考虑贪心，将 $1$ 插入 $0$ 中，由于 $c$ 串所要满足的性质定下了每一个 $1$ 可以放置的区间，所以我们应该将每一段的 $1$ 尽可能向后放，然后检查后面的每一段能不能接着放 $1$，如果可以放则放，不可以则重新另起一段，再从这一段的最后面开始放 $1$。

满心欢喜的交上去，你会发现红了一片，这是为什么捏？

考虑这么一组数据：

```
1 1 1 1 0 0
0 1 1 1 1 0
```

我们如果按照上面的贪心策略，会得到答案 `0 1 1 1 1 0`，但显然 `1 1 1 1 0 0` 更优。这是因为如果我们在第一位上可以放 $1$，并且有一个串的前面有一部分 $0$，第一段 $1$ 的后面又有一部分 $0$ 时，我们把 $1$ 往后放的策略就会使两段 $0$ 分开，这时就应该把第一段 $1$ 放在最前头，使得保证在同等贡献数量的 $1$ 的情况下，$0$ 的贡献也尽可能大。也非常好处理，让第一个 $1$ 在最开头就好了，剩下的还上面的贪心一致。

实现大概就是单指针，只需要枚举放 $1$ 的位置，遍历一遍存储答案的数组统计即可，时间复杂度 $O(n)$。

$Code$
```
#include<bits/stdc++.h>
#define int long long
using namespace std;

namespace LgxTpre
{
    static const int MAX=500010;
    static const int INF=20070707070707;

    int n,m,len;
    char a[MAX],b[MAX];
    int posa[MAX],cnta;
    int posb[MAX],cntb;
    int L[MAX],R[MAX];
    int num[MAX],ans;

    inline int getans(int begin)
    {
        int sum=0;
        memset(num,0,sizeof num);
        num[begin]=1;
        for(int i=2,last=begin;i<=m;++i)
            if(last+1>=L[i]&&last+1<=R[i])
                ++last,num[last]=1;
            else    
                last=R[i],num[last]=1;
        for(int i=1;i<len;++i)
            if(num[i]==num[i+1])
                ++sum;
        return sum;
    }

    inline void lmy_forever()
    {
        scanf("%lld%lld",&n,&m); len=n+m;
        scanf("%s",a+1); scanf("%s",b+1);
        for(int i=1;i<=len;++i) if(a[i]=='1') posa[++cnta]=i;
        for(int i=1;i<=len;++i) if(b[i]=='1') posb[++cntb]=i;
        for(int i=1;i<=m;++i)
            L[i]=min(posa[i],posb[i]),
            R[i]=max(posa[i],posb[i]);
        ans=max(ans,getans(R[1]));
        if(L[1]==1) ans=max(ans,getans(L[1]));
        cout<<ans;
        return;
    }
}


signed main()
{
    LgxTpre::lmy_forever();
    return (0-0);
}
```

---

### 题解 3：ARC132D 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-05-22 18:18
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/otjhkk7a

提供一个 dp 思路。

下文设串长为 $n$，串中 $1$ 个数为 $m$。

考虑如何求 $d(s, t)$。设 $s$ 的 $1$ 位置分别为 $a_1, a_2, ..., a_m$，$t$ 的 $1$ 位置分别为 $b_1, b_2, ..., b_m$。那么 $d(s, t) = \sum\limits_{i=1}^m |a_i - b_i|$。

更进一步地，对于串 $s'$，设 $s'$ 的 $1$ 位置分别为 $c_1, c_2, ..., c_m$，那么 $\forall i \in [1, m], c_i \in [\min(a_i, b_i), \max(a_i, b_i)]$ 是 $d(s, s') = d(s', t)$ 的充要条件。设 $l_i = \min(a_i, b_i), r_i = \max(a_i, b_i)$。

考虑转化题中的 "beauty"，相当于最小化极长同字符连续段个数。

考虑 dp。设 $f_i$ 表示填完前 $i$ 个 $1$ 的最小极长连续段个数。枚举 $j$ 表示第 $j \sim i$ 个 $1$ 放一起，合法当且仅当 $l_i - r_j + 1 \le i - j + 1 \le r_i - l_j + 1$，此时有转移 $f_i = f_{j-1} + 2$，表示先加一段 $0$ 再加一段 $1$。

注意处理开头一段是 $1$ 和末尾一段是 $1$ 的情况。

感性理解，对于每个 $i$，合法的 $j$ 一定形成一个区间，因为不可能 $j_1 \sim i$ 能放一起但是 $j_2 \sim i$ 不能（$j_1 < j_2$）。可以二分得出左端点，然后使用线段树优化。可以做到 $O(n \log n)$，已经可以通过。

更进一步，发现对于每个 $i$，最左合法转移点单调不降。并且由于这个性质，$f_i$ 单调不降。可以双指针维护每个 $i$ 的最左合法转移点，然后 $O(1)$ 转移。总时间复杂度降至 $O(n)$。

[$O(n \log n)$ 的 code](https://atcoder.jp/contests/arc132/submissions/41626274)

[$O(n)$ 的 code](https://atcoder.jp/contests/arc132/submissions/41627023)

---

### 题解 4：题解：AT_arc132_d [ARC132D] Between Two Binary Strings

- 作者：Autobot（UID 819366）
- 发布时间：2025-10-08 13:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j2s4xk4o

考虑从 $d(s_1,s_2)$ 入手，设 $s_1$ 中第 $i$ 个 $1$ 的位置为 $wz1_i$，$s2$ 中第 $i$ 个 $1$ 的位置为 $wz2_i$，我们发现 $d(s_1,s_2)=\sum\limits_{i=1}^m \left|wz1_i-wz2_i\right|$，所以对于一个合法的 $s_3$，同样的设第 $i$ 个 $1$ 的位置为 $wz3_i$，满足 $\min(wz1_i,wz2_i)\le wz3_i\le \max(wz1_i,wz2_i)$。这样就很容易了，考虑贪心构造 $s_3$，对于 $2\le i\le m$，如果能接上 $i-1$ 的位置就接，如果不能就尽量往后选，即选 $\max(wz1_i,wz2_i)$。特别的，$i=1$ 时，分 $2$ 种情况，选 $\min(wz1_i,wz2_i)$ 以及选 $\max(wz1_i,wz2_i)$，取最大值即可。  
代码如下：  
```cpp
#include<bits/stdc++.h>
using namespace std;
long long n,m,wz1[600010],wz2[600010],ans[1200010];
string s1,s2;
int main(){
	scanf("%lld%lld",&n,&m);
	cin>>s1>>s2;
	s1=" "+s1,s2=" "+s2;
	long long idx=0,pre;
	for(int i=1;i<=n+m;i++)
		if(s1[i]=='1')wz1[++idx]=i;
	idx=0;
	for(int i=1;i<=n+m;i++)
		if(s2[i]=='1')wz2[++idx]=i;
	pre=min(wz1[1],wz2[1]),ans[pre]=1;
	for(int i=2;i<=m;i++){
		long long l=min(wz1[i],wz2[i]),r=max(wz1[i],wz2[i]);
		if(l<=pre+1&&pre+1<=r)pre++;
		else pre=r;
		ans[pre]=1;
	}
	long long cnt1=0,cnt2=0;
	for(int i=1;i<=n+m-1;i++)
		if(ans[i]==ans[i+1])cnt1++;
	memset(ans,0,sizeof(ans));
	pre=max(wz1[1],wz2[1]),ans[pre]=1;
	for(int i=2;i<=m;i++){
		long long l=min(wz1[i],wz2[i]),r=max(wz1[i],wz2[i]);
		if(l<=pre+1&&pre+1<=r)pre++;
		else pre=r;
		ans[pre]=1;
	}
	for(int i=1;i<=n+m-1;i++)
		if(ans[i]==ans[i+1])cnt2++;
	printf("%lld",max(cnt1,cnt2));
	return 0;
}
```

---

### 题解 5：题解：AT_arc132_d [ARC132D] Between Two Binary Strings

- 作者：happy_zero（UID 731925）
- 发布时间：2024-08-26 18:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/d3wosdls

首先考虑 $dis(s_1,s_2)$ 如何求。不妨只关注 $1$，那么目标就是把 $s_1$ 中的 $1$ 挪到 $s_2$ 的位置。如果两个 $1$ 移动的路径有交叉，则重叠的那段是无用的，一定不最优，所以为了不有重叠，就要将 $s_1$ 中的第 $i$ 个 $1$ 移到 $s_2$ 中第 $i$ 个 $1$ 的位置。

因此设 $s_1$ 中第 $i$ 个 $1$ 的位置为 $a_i$，$s_2$ 中第 $i$ 个 $1$ 的位置为 $b_i$，则 $dis(s_1,s_2)=\sum_{i=1}^m |a_i-b_i|$。

而对于“中间”这个限制，设 $s_3$ 中第 $i$ 个 $1$ 的位置为 $c_i$，则有：$\sum_{i=1}^m|a_i-b_i|=\sum_{i=1}^m|a_i-c_i|+|c_i-b_i|$，根据初中数学知识，当且仅当 $\forall i,min(a_i,b_i)\le c_i\le max(a_i,b_i)$ 时成立。

不难得出一个序列的美丽值其实就是序列长度减去连续 $01$ 段的数量，于是问题转化成了：将 $m$ 个 $1$ 放到 $n+m$ 个位置中，剩下填 $0$，第 $i$ 个 $1$ 必须放在 $[l_i,r_i]$ 中，最小化连续 01 段的段数。

贪心的策略是：不断放入 $1$，如果可以接上当前的连续 $1$ 段则接上，否则单独放一段。每一段在合法的范围内可以随便放，特别的，如果是头尾可以接上 $1$ 或 $n+m$ 就尽量放，这样头尾就可以减一段。

但有个小问题：若一个 $1$ 既可以接在前一段也可以接在后一段，这样是强制把它接在前面一段的，这样在第一段的时候可能会出事，因为接在前面可能会限制第一段不能放在头，例如样例 3 就是这种情况。一个解决办法是跑两遍取 $\min$，一遍正常跑，一遍强制第一个（如果可以）放在第 $1$ 个位置。

注意特判 $n=0$ 或 $m=0$ 的情况。时间复杂度 $O(n+m)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 3e5 + 5;
int n, ts, l[N], r[N];
int cal() {
	int ans = 0, nl = 0, nr = 0, now = 0;
	for (int i = 1; i <= ts; i++) {
		if (!nl) nl = l[i], nr = r[i], now = i;
		nl = max(nl, l[i] - (i - now));
		nr = min(nr, r[i] - (i - now));
		if (i == ts || l[i + 1] - (i + 1 - now) > nr || r[i + 1] - (i + 1 - now) < nl) {
			ans++;
			if (now == 1 && nl != 1) ans++;
			if (i != ts || nr + (i - now) != n || (now == 1 && nl == 1)) ans++;
			//除掉了 n=0 的情况，如果接在前面就不能接在后面了
			nl = nr = now = 0;
		}
	}
	return ans;
}
int main() {
	int m; cin >> n >> m; n += m;
	if (n == m || !m) return cout << n - 1 << '\n', 0;
	for (int i = 1; i <= n; i++) {
		char x; cin >> x;
		if (x == '1') l[++ts] = i;
	} ts = 0;
	for (int i = 1; i <= n; i++) {
		char x; cin >> x;
		if (x == '1') r[++ts] = i;
	}
	for (int i = 1; i <= ts; i++)
		if (l[i] > r[i]) swap(l[i], r[i]);
	int ans = cal();
	if (l[1] == 1) r[1] = 1;
	ans = min(ans, cal());
	cout << n - ans << '\n';
	return 0;
}
```

---

### 题解 6：ARC132D 题解

- 作者：intel_core（UID 117771）
- 发布时间：2023-08-29 10:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xqoar86q

注意到一次有用的交换一定是交换一个 0 和一个 1 。所以可以看成把一个 1 挪了一个位置。

我们把两个字符串里 1 的位置取出来，记为 $x_1,x_2,\cdots x_m$, $y_1,y_2,\cdots,y_m$。

这样满足要求的字符串只需要让第 $i$ 个 1 的位置在 $x_i$ 和 $y_i$ 之间即可。

贪心的使 1 的段数尽量少即可。从前往后扫，每次看一下能不能和当前的段拼成一个，不能就再加一段。

复杂度线性。

---

### 题解 7：题解：AT_arc132_d [ARC132D] Between Two Binary Strings

- 作者：SClan_Official（UID 911054）
- 发布时间：2026-03-21 11:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4pkr0f2h

> 神秘题目在最后坑我一手。

首先一个经典的 trick 是，这个距离函数 $d$ 相当于，首先把两个字符串的 $1$ 的位置存入两个数组 $a,b$（长度需要相同，不然 $1$ 的个数就不同就无解），然后对应项差的绝对值之和（$\displaystyle\sum_{i=1}^m \lvert a_i-b_i\rvert $）就是答案。

为什么？首先显然不会交换相邻两个相同的字符。也就是说，两个 $1$ 之间的位置关系不变（因为，如果有变化，那么唯一的方法就是交换这两个一，然而这一定是不优的）。那么，让两边的 $1$ 对齐的最小距离就是位置之差的绝对值之和。

那么，这个“在中间”的性质是什么呢？很显然，是对于每个 $1$ 的位置 $c_i$，都要满足 $\min(a_i,b_i)\le c_i\le \max(a_i,b_i)$。因为 $\lvert a-c\rvert + \lvert b-c\rvert \ge \lvert a-b\rvert$，而取等的条件就是 $\min(a_i,b_i)\le c_i\le \max(a_i,b_i)$。

然后考虑这个“美丽度”。显然，这个可以转化为最小化“相邻的不同的字符的个数 $k$”，此时美丽度就是 $n+m-1-k$。我们上面都在用 $1$ 的位置进行表述，那么尝试用相同的方法表述美丽度。也就是，表述 $k$。

一般来讲，$k$ 应该是位置数组的极长连续段（值域连续）个数的两倍。因为，对于每一个极长连续段，其左右两边都不存在数字，对应到字符串中就是 $0111\dots 1110$。会有 $2$ 的贡献。

然而，左右两边的字符可能不存在。也就是说，可能是 $111\dots1110$ 或者 $0111\dots 111$ 或者全 $1$。此时不应当统计端点。

那么，我们先不管这个，直接来求解。显然每个 $c$ 的范围互不包含，那么贪心，每次如果能和上一次接上那就直接接上，否则直接跳到右端点。

现在回来考虑边界。左边界的话，使用两次贪心，第一次直接不考虑左边界，第二次 $c_1$ 必须等于 $1$。对于右边界，上面的贪心过程已经保证了右边界尽量大，结束的时候判断一下即可。

对于我的实现方式，全 $0$ 会挂掉，因为表示“上一个 $1$ 的位置”的变量会始终为 $0$（或 $-1$），就在结束的时候认为是 $111...\dots 10$ 的形式。需要特判全零。

时间复杂度 $O(n+m)$。

:::info[sub&code]
[sub](https://atcoder.jp/contests/arc132/submissions/74250112)。

```cpp
/*
这是 ABC 的 D 吧。。

显然距离就是对应 1 的差的绝对值之和

在其之间 就是 在两个对应的 1 之间

每次左右端点都必然增加

贪心即可
*/
#include <cstdio>
#include <string>
#include <iostream>

using namespace std;

int sp[300005], tp[300005];
int l[300005], r[300005];

int main()
{
	int n, m;
	scanf("%d%d", &n, &m);
	string s, t;
	cin >> s >> t;
	if(m == 0)
	{
		printf("%d\n", n - 1);
		return 0;
	}
	int cur = 0;
	for(int i=0;i<s.size();i++)
	{
		if(s[i] == '1') sp[++cur] = i + 1;
	}
	cur = 0;
	for(int i=0;i<t.size();i++)
	{
		if(t[i] == '1') tp[++cur] = i + 1;
	}
	for(int i=1;i<=m;i++)
	{
		l[i] = min(sp[i], tp[i]);
		r[i] = max(sp[i], tp[i]);
	}
	int lst = -1;
	int sum1 = 0, sum2 = 0;
	for(int i=1;i<=m;i++)
	{
		if(l[i] <= lst + 1 && lst + 1 <= r[i])
		{
			lst++;
		}
		else
		{
			lst = r[i];
			sum1+=2;
			// printf("sum += 2\n");
			if(i == 1) sum1--;
		}
		// printf("lst = %d\n", lst);
	}
	if(lst != n + m) sum1++;
	if(l[1] != 1) sum2 = 0x3f3f3f3f;
	else
	{
		lst = 0;
		for(int i=1;i<=m;i++)
		{
			if(l[i] <= lst + 1 && lst + 1 <= r[i])
			{
				lst++;
			}
			else
			{
				lst = r[i];
				sum2+=2;
				// printf("sum += 2\n");
				// if(i == 1) sum1--;
			}
			// printf("lst = %d\n", lst);
		}
		if(lst != n + m) sum2++;
	}
	printf("%d\n", n + m - 1 - min(sum1, sum2));
	return 0;
}
```
:::

---

### 题解 8：题解：AT_arc132_d [ARC132D] Between Two Binary Strings

- 作者：liukangyi（UID 875889）
- 发布时间：2025-10-08 11:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/slm2tqem

# 分析
$d(s1,s3)=d(s1,s2)+d(s2,s3)$ 这个要求，其实可以形象地翻译一下：$s2$ 是 $s1$ 最快变换到 $s3$ 操作过程中的状态之一。

然后这题相当于给出了 $s1$ 和 $s3$，考虑 $s1$ 最快变换到 $s3$ 的过程，贪心地想：$s1$ 中的第 $i$ 个 $0$ 会对应移到 $s3$ 中的第 $i$ 个 $0$，所以 $p_{2,i} \in limit_i$，其中 $p_{j,i}$ 表示 $s_j$ 中第 $i$ 个 $0$ 的位置，$limit_i=[\min(p_{1,i},p_{3,i}),\max(p_{1,i},p_{3,i})]$。

这样的话，$s2$ 中的 $n$ 个 $0$ 都被限制了位置，然后为了让相邻相同的尽量多，我们需要尽量把 $0$ 安排在一起，那么一个贪心的策略就是按左端点排序后，尽量选右边的去和后面的 $0$ 靠在一起，然后就能统计出 $0$ 最少被分成几段，但需要注意的是，如果有一段 $0$ 在开头或者结尾那么 $1$ 就能被少分一段，所以需要特判一下。

---
# 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=6e5;
int n,m;
int tot1,tot2,ans1,ans2;
int a[N+5],b[N+5];
char s1[N+5],s2[N+5];
int main(){
	scanf("%d%d%s%s",&n,&m,s1+1,s2+1);
	for(int i=1;i<=n+m;++i){
		if(s1[i]=='0')
			a[++tot1]=i;
		if(s2[i]=='0')
			b[++tot2]=i;
	}
	if(n==0){
		printf("%d",m-1);
		return 0;
	}
	for(int i=1;i<=n;++i)
		if(a[i]>b[i])
			swap(a[i],b[i]);
	int now=b[1],cnt=1;
	for(int i=2;i<=n;++i){
		if(a[i]<=now+1){
			if(now+1==n+m)
				++ans1;
			++now;
		}
		else{
			if(b[i]==n+m)
				++ans1;
			++cnt;
			now=b[i];
		}
	}
	ans1+=n-1-(cnt-1)+m-1-cnt+(b[1]==1);
	now=a[1],cnt=1;
	for(int i=2;i<=n;++i){
		if(a[i]<=now+1){
			if(now+1==n+m)
				++ans2;
			++now;
		}
		else{
			if(b[i]==n+m)
				++ans2;
			++cnt;
			now=b[i];
		}
	}
	ans2+=n-1-(cnt-1)+m-1-cnt+(a[1]==1);
	printf("%d",max(ans1,ans2));
	return 0;
}
```

---

### 题解 9：题解：AT_arc132_d [ARC132D] Between Two Binary Strings

- 作者：zengzidi（UID 1363092）
- 发布时间：2025-10-08 15:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yqkgtllr

可以发现，一个字符串的美丽值等于其总长度减去其联通块个数，所以题目就变成了找到符合要求的 $s_3$ 中最小的联通块个数。\
此外，对于每一个符合要求的 $s_3$，第 $i$ 字符 `1` 只会出现在 $s_1$ 和 $s_2$ 的第 $i$ 个字符 `1` 的位置之间。

我们可以贪心的尽可能将第 $i$ 个字符 `1` 接到第 $i-1$ 个后面。如果第 $i$ 个字符 `1` 能出现的位置内，没有能接到第 $i-1$ 个后面的，则将它放到能出现的位置的最末尾，使第 $i+1$ 个尽可能的能接上来。\
第 $1$ 个字符 `1` 既有可能放到能出现的位置的最末尾，使第 $2$ 个可以接上，但也有可能放在最开头，可以让开头少一个由 `0` 组成的联通块。所以要计算两次，一次放在最开头，前提是第 $1$ 个 `1` 可以出现在第一个位置，还有一次放在最末尾。

最后放上代码。
```cpp
#include<bits/stdc++.h>
#define int long long 
using namespace std;
const int maxn=6e5+5; 
int n,m,b[maxn],a[maxn],c[maxn];
string S1,S2;
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>m>>n;
	cin>>S1;
	cin>>S2;
	S1="#"+S1,S2="#"+S2;
	int len=n+m;
	for(int i=1,j=1;i<=len;i++)if(S1[i]=='1')a[j++]=i;//第i个1能放的左端点 
	for(int i=1,j=1;i<=len;i++)if(S2[i]=='1')b[j++]=i;//第i个1能放的右端点 
	for(int i=1;i<=n;i++)if(a[i]>b[i])swap(a[i],b[i]); 
	int z=-1e15;
	if(a[1]==1)//将第1个1放在开头 
	{
		memset(c,0,sizeof c);
		int u=1,s=0;//u为上一个1的位置 
		c[1]=1;
		for(int i=2;i<=n;i++)
		{
			u++;
			if(a[i]<=u && u<=b[i])//能接上 
			{
				c[u]=1;
				continue;
			}
			u=b[i];//接不上的放最右边 
			c[u]=1;
		}
		for(int i=1;i<len;i++)if(c[i]==c[i+1])s++; 
		z=s;
	}
	memset(c,0,sizeof c);
	int u=b[1],s=0;
	c[u]=1;
	for(int i=2;i<=n;i++)
	{
		u++;
		if(a[i]<=u && u<=b[i])
		{
			c[u]=1;
			continue;
		}
		u=b[i];
		c[u]=1;
	}
	for(int i=1;i<len;i++)if(c[i]==c[i+1])s++; 
	z=max(z,s);
	cout<<z;
    return 0;
}
```

---

### 题解 10：题解：AT_arc132_d [ARC132D] Between Two Binary Strings

- 作者：dongzhenmao（UID 1145602）
- 发布时间：2025-10-08 15:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/latyg7de

考虑字符串 $s1,s3$ 中的 $\texttt{1}$，的变化，发现满足 $d$ 限制的仅仅只有 $\texttt{1}$ 在变化路上，变化范围为一个区间。

显然考虑动规，$dp_{i,j}$ 表示考虑到第 $i$ 个 $\texttt{1}$，平且其在位置 $j$ 上所有 $\texttt{1}$ 产生的贡献。此时转移是显然的。我们直接考虑上 $\texttt{0}$ 的贡献，$\texttt{1}$ 接上了就是 $1$，没接上贡献就是中间 $\texttt{0}$ 的个数 $-1$。此时复杂度 $O(n^2)$。

考虑优化，发现直接优化计算 $\texttt{0}$ 的贡献很难搞，遂考虑挖性质。注意到仅考虑单数码的情况下，其造成的贡献为总个数减去总段数加一。那我们转移方程可以变为当前 $\texttt{1}$ 的贡献减掉 $\texttt{0}$ 的段数，最后再加回去就好。

考虑优化，可以发现每一次转移答案只分 $3$ 段。
```
a: |____|_______|____|
b:    |____________________|
b:           |____________________|
b:                |____________________|
```
证明：$a = \{v, v - 1, v - 2\}$。转移到 $b = \{v + 1, v, v - 1\}$ 或 $b = a$ 或 $b = \{v -1, v - 2, v - 3\}$。

转移方式见这段代码或者上文，有的段长度可能为 $0$。

```cpp
    for (int i = 1; i < _v.size(); ++i) {
        const pos v = _v[i];
        range now; now.l = v.bg;
        if (now.l <= ls.m) {
            now.v = ls.v + 1;
            now.m = ls.m + 1;
            now.r = ls.r + 1;
        } else if (now.l <= ls.r) {
            now.v = ls.v;
            now.m = ls.r + 1;
            now.r = v.ed;
        } else {
            now.v = ls.v - 1;
            now.m = now.r = v.ed;
        }
        ls = now;
    }
```

所以我们的 $dp$ 就可以每一次记录分段点了，注意边界条件。

---

### 题解 11：题解：AT_arc132_d [ARC132D] Between Two Binary Strings

- 作者：ElderFour（UID 644055）
- 发布时间：2025-10-08 10:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/i5kbf4rn

## 简要题意
给定两个包含 $N$ 个 $0$ 和 $M$ 个 $1$ 的字符串 $s$ 和 $t$。我们称交换相邻两个字符为一次操作，那么通过最少的操作次数使 $t$ 变成 $s$ 的过程中，美丽度最大的那个 $t$，即在操作过程中的 $t$。这里一个字符串的美丽度定义为相邻的两个字符相等的个数。
## 思路
首先我们有一个较为朦胧的思路，就是把一些原本分开的 $0$ 和 $1$ 聚在一起，形成一个块，从而把美丽度增大。那么接下来就考虑一个字符在操作过程中的可能位置有哪些。

因为我们知道它要求最小的操作次数，所以 $s$ 中第 $i$ 个 $1$ 和 $t$ 中的第 $i$ 个 $1$ 相对应。我们令这两个字符位置为 $l$ 和 $r$。那么显然是从 $l$ 移动到 $r$，所以说这个 $1$ 的可能位置为 $[l,r]$。这个显然是可以 $O(N)$ 求出的。

由于 $s$ 的第 $i$ 个 $1$ 显然其位置互不相同且单调递增，$t$ 的 $1$ 同理。因此每一个区间的 $l$ 使单调递增的，$r$ 也是单调递增的。因此任意两个区间不互相包含。

接下来我们往目标字符串填数。当我们希望两个 $1$ 相邻的时候，贪心的想，显然是前面的 $1$ 尽量靠后，后面的 $0$ 尽量往前。因此当我们发现我们无法续上上一个 $1$ 的时候，我们就把当前这个 $1$ 安排在当前区间的最后。

最后填完数，注意除了 $1$ 以外，剩下的数都是 $0$，因此还要统计 $0$ 相邻相等的数量。

因为有些时候优先让 $0$ 聚在一起比让 $1$ 聚在一起更优，因此还要用 $0$ 填一次。

```cpp
//code by 201012280925LSY
#include<bits/stdc++.h>
using namespace std;
const int N=300010;
int tmp[2],n,m,len,answer,ans[N],cnt[2],dis[2][N],lst,tys;//0/1 第 i 哥在哪里 
pair<int,int>pos[N];
string s,t;
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n>>m>>s>>t;
	s=' '+s,t=' '+t;
	len=n+m;
	for(int i=1;i<=len;i++)
	{
		dis[s[i]-'0'][++cnt[s[i]-'0']]=i;
	}
	for(int i=1;i<=len;i++)
	{
		tmp[t[i]-'0']++;
		pos[i].first=i;
		pos[i].second=dis[t[i]-'0'][tmp[t[i]-'0']];
		if(pos[i].second<pos[i].first)swap(pos[i].second,pos[i].first);
	}
	for(int i=1;i<=len;i++)
	{
		if(t[i]=='0')continue;
		if(ans[tys]<pos[i].first-1||tys==0)ans[tys+1]=pos[i].second,tys++;
		else ans[tys+1]=ans[tys]+1,tys++;
	}
	ans[0]=0;
	for(int i=1;i<=tys;i++)
	{
		if(ans[i]-ans[i-1]>=3)
		{
			answer+=(ans[i]-ans[i-1]-2);
		}
		else if(ans[i]-ans[i-1]==1&&i>1)answer++;
	}
	if(ans[tys]<len)answer+=(len-ans[tys]-1);
	int maxx=0;
	tys=0;
	for(int i=1;i<=len;i++)
	{
		if(t[i]=='1')continue;
		if(ans[tys]<pos[i].first-1||tys==0)ans[tys+1]=pos[i].second,tys++;
		else ans[tys+1]=ans[tys]+1,tys++;
	}
	ans[0]=0;
	for(int i=1;i<=tys;i++)
	{
		if(ans[i]-ans[i-1]>=3)
		{
			maxx+=(ans[i]-ans[i-1]-2);
		}
		else if(ans[i]-ans[i-1]==1&&i>1)maxx++;
	}
	if(ans[tys]<len)maxx+=(len-ans[tys]-1);
	cout<<max(maxx,answer)<<"\n";
	return 0;
} 
```

---

