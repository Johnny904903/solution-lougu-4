# AT_arc194_c [ARC194C] Cost to Flip

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, 二分, 树状数组, 前缀和
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc194_c

## 题目描述

给定两个仅由 $0$ 和 $1$ 组成的长度为 $N$ 的整数序列 $A = (A_1, A_2, \ldots, A_N)$ 和 $B = (B_1, B_2, \ldots, B_N)$。

你可以对 $A$ 进行任意次（包括零次）如下操作：
1. 选择一个满足 $1 \leq i \leq N$ 的整数 $i$，将 $A_i$ 的值反转（若原值为 $0$ 则改为 $1$，若原值为 $1$ 则改为 $0$）。
2. 支付操作成本 $\sum_{k=1}^N A_kC_k$ 元。注意：此处的 $A$ 是步骤 1 修改后的值。

请求出将 $A$ 变为 $B$ 所需支付的最小总成本。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$\
> $A_1$ $A_2$ $\ldots$ $A_N$\
> $B_1$ $B_2$ $\ldots$ $B_N$\
> $C_1$ $C_2$ $\ldots$ $C_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
4
0 1 1 1
1 0 1 0
4 6 2 9
```

### 样例输出 #1

```text
16
```

### 样例输入 #2

```text
5
1 1 1 1 1
1 1 1 1 1
1 1 1 1 1
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
20
1 1 1 1 0 0 1 1 0 0 0 1 0 1 0 1 1 0 1 0
0 0 0 1 1 1 0 1 1 0 0 0 0 0 0 1 0 1 0 0
52 73 97 72 54 15 79 67 13 55 65 22 36 90 84 46 1 2 27 8
```

### 样例输出 #3

```text
2867
```

## 提示

### 约束条件
- $1 \leq N \leq 2 \times 10^5$
- $A_i, B_i \in \{0, 1\}$
- $1 \leq C_i \leq 10^6$
- 输入均为整数

### 样例解释 1

考虑以下操作步骤：
- 反转 $A_4$，此时 $A = (0, 1, 1, 0)$。支付成本 $0 \times 4 + 1 \times 6 + 1 \times 2 + 0 \times 9 = 8$ 元。
- 反转 $A_2$，此时 $A = (0, 0, 1, 0)$。支付成本 $0 \times 4 + 0 \times 6 + 1 \times 2 + 0 \times 9 = 2$ 元。
- 反转 $A_1$，此时 $A = (1, 0, 1, 0)$，与 $B$ 一致。支付成本 $1 \times 4 + 0 \times 6 + 1 \times 2 + 0 \times 9 = 6$ 元。

总成本为 $8 + 2 + 6 = 16$ 元，这是可能的最小值。

### 样例解释 2

初始时 $A$ 已与 $B$ 一致，无需进行任何操作。

翻译由 DeepSeek R1 完成

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_arc194_c [ARC194C] Cost to Flip

- 作者：2huk（UID 748509）
- 发布时间：2025-03-13 11:49
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/kjgzrock

考虑贪心：$0\to 0$ 不用操作。$1\to 0$ 肯定尽可能先操作，$0 \to 1$ 尽可能后操作。$1 \to 0$ 的按 $c_i$ 从大到小操作，$0 \to 1$ 的按 $c_i$ 从小到大排序。

但是注意到如果不管 $1 \to 1$ 的，那么总收益会加上 $n \times c_i$，$c_i$ 很大就寄了。

所以我们会将 $1 \to 1$ 的先改成 $0$ 再改成 $1$。换言之把 $1 \to 1$ 的拆成 $1 \to 0$ 的和 $0 \to 1$ 的。

注意到如果拆的话肯定先拆 $c_i$ 大的再拆 $c_i$ 小的。于是将 $1 \to 1$ 的按照 $c_i$ 从大到小排序，然后枚举**拆前几个**。

如果已经处理好了只拆前 $k$ 个的答案，考虑求解再拆第 $k +1$ 个后的答案。如果之前所有 $1 \to 0$ 的操作代价为 $a_1,a_2,\dots, a_m$，所有 $0 \to 1$ 的操作代价为 $b_1,b_2,\dots,b_n$（包含前 $k$ 个拆的）。那么可以二分找到 $p,q$ 使得 $a_p \ge c_k \ge a_{p+1},b_q \le c_k \le b_{q+1}$，那么 $a_{p+1\dots m}$ 和 $b_{q+1,n}$ 都会多贡献一秒。

在值域上添加一个数，求小于等于/大于等于某个数的数量和总和可以用树状数组维护。

```cpp
// Problem: C - Cost to Flip
// Contest: AtCoder - AtCoder Regular Contest 194 (Div. 2)
// URL: https://atcoder.jp/contests/arc194/tasks/arc194_c
// Memory Limit: 1024 MB
// Time Limit: 2000 ms
// 
// Powered by CP Editor (https://cpeditor.org)

#include <bits/stdc++.h>

using namespace std;

#define int long long

const int N = 1e6 + 10;

int n, a[N], b[N], c[N];
vector<int> A, B, C;

struct BIT {
	int tr[N];
	
	void modify(int x, int y) {
		for (int i = x; i < N; i += i & -i) tr[i] += y;
	}
	
	int query(int x) {
		int res = 0;
		for (int i = x; i; i -= i & -i) res += tr[i];
		return res;
	}
}Sum, Cnt;

int suf[N];

signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> n;
	
	for (int i = 1; i <= n; ++ i ) {
		cin >> a[i];
	}
	for (int i = 1; i <= n; ++ i ) {
		cin >> b[i];
	}
	for (int i = 1; i <= n; ++ i ) {
		cin >> c[i];
		if (a[i] == 1 && b[i] == 0) A.push_back(c[i]);
		else if (a[i] == 0 && b[i] == 1) B.push_back(c[i]);
		else if (a[i] == 1 && b[i] == 1) C.push_back(c[i]);
	}
	
	int sum = 0, res;
	sort(A.begin(), A.end(), greater<int>());
	sort(B.begin(), B.end());
	sort(C.begin(), C.end(), greater<int>());
	
	for (int i = 0; i < A.size(); ++ i ) {
		sum += A[i] * i;
	}
	for (int i = 0; i < B.size(); ++ i ) {
		sum += B[i] * (B.size() - i);
	}
	for (int i = 0; i < C.size(); ++ i ) {
		sum += C[i] * (A.size() + B.size());
	}
	
	for (int i = (int)C.size() - 1; ~i; -- i ) {
		suf[i] = suf[i + 1] + C[i];
	}
	
	res = sum;
	
	for (int i = 0; i < A.size(); ++ i ) {
		Sum.modify(A[i], A[i]);
		Cnt.modify(A[i], 1);
	}
	for (int i = 0; i < B.size(); ++ i ) {
		Sum.modify(B[i], B[i]);
		Cnt.modify(B[i], 1);
	}
	
	for (int i = 0; i < C.size(); ++ i ) {
		sum += Sum.query(C[i]);
		sum += (A.size() + B.size() + 2 * (i + 1) - Cnt.query(C[i]) - 1) * C[i];
		sum -= (A.size() + B.size() + 2 * i) * C[i];
		sum += suf[i + 1] * 2;
		res = min(res, sum);
		Sum.modify(C[i], C[i]);
		Cnt.modify(C[i], 1);
	}
	
	cout << res;
	
	return 0;
}
```

---

### 题解 2：AT_arc194_c [ARC194C] Cost to Flip

- 作者：Jerrywang09（UID 535063）
- 发布时间：2025-05-17 21:17
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/82ig7h9b

很有意思的题目！给一个全程无需树状数组的解法。

首先有一个很简单的思路：设两个序列 $v_1=\{c_i|a_i=1\land b_i=0\},v_2=\{c_i|a_i=0\land b_i=1\}$。把 $v_1$ 从大到小排序，$v_2$ 从小到大排序，依次翻转 $v_1$，然后翻转 $v_2$。

不难发现这样是错的。假设 $c_x$ 非常大，然而 $a_x=1\land a_y=1$，这也就意味着按上述操作，$c_x$ 这么一个非常大的累赘会在每一步中贡献代价，不优。

再设序列 $v=\{c_i|a_i=1\land b_i=1\}$，从大到小排序。**考虑增量法求答案**。也就是说，考虑 $v_1\sim v_i$ 这些 $1$ 都是先删后加回，其余的 $1$ 保持不变。这会对答案有如下图的贡献：

```cpp
1 2 3 4 5        1 2 3 4 5
* * * * *        * * * * *
  * * * *          * * * *
                     * * *    <- 把 2 删掉
  * * *            ? * *
  *   *            ?   *
              =>
                   *   *      <- 再把 2 加回来
  *   *   *        *   *   *
```
上图中用 `*` 表示 $1$，假设位置 $2$ 上这个 $1$ 改成 $0$ 后又改成 $1$，多出了箭头所指的两步。但是，`?` 的两处原来是 $1$，现在 $1$ 缺席了。

在什么时间删，又在什么时间加回来呢？考虑结合上原来的思路，即可二分找到位置。**注意内置的二分函数的使用**。细节很多。

```cpp
// C - Cost to Flip
#include <cstdio>
#include <iostream>
#include <vector>
#include <algorithm>
#define ll long long
#define rep(i, s, t) for(int i=s; i<=t; ++i)
#define debug(x) cout<<#x<<":"<<x<<endl;
const int N=200010;
using namespace std;
char buf[1<<21], *p1=buf, *p2=buf;
#define gc() (p1==p2 && (p2=(p1=buf)+fread(buf,1,1<<21,stdin),p1==p2)?EOF:*p1++)
inline int read()
{
    int x=0, f=1; char c=gc();
    while(c<'0' || c>'9') c=='-' && (f=-1), c=gc();
    while('0'<=c && c<='9') x=(x<<3)+(x<<1)+c-'0', c=gc();
    return x*f;
}

int n, a[N], b[N], c[N]; ll s, tmp1[N], tmp2[N], cur, ans, delta;
int v1[N], n1, v2[N], n2, v[N], m;

int main()
{
#ifdef Jerrywang
    freopen("E:/OI/in.txt", "r", stdin);
#endif
    n=read();
    rep(i, 1, n) a[i]=read();
    rep(i, 1, n) b[i]=read();
    rep(i, 1, n) c[i]=read();
    rep(i, 1, n)
    {
        if(a[i]) s+=c[i];
        if(a[i] && !b[i]) v1[++n1]=c[i]; // 删除多余的1
        if(!a[i] && b[i]) v2[++n2]=c[i]; // 添加没有的1
        if(a[i] && b[i]) v[++m]=c[i];
    }
    sort(v1+1, v1+n1+1, greater<int>());
    sort(v2+1, v2+n2+1);
    sort(v+1, v+m+1, greater<int>());
    tmp1[0]=s;
    rep(i, 1, n1) s-=v1[i], tmp1[i]=s, ans+=s;
    tmp2[0]=s;
    rep(i, 1, n2) s+=v2[i], tmp2[i]=s, ans+=s;
    cur=ans;
    rep(i, 1, m)
    {
        int p1=lower_bound(v1+1, v1+n1+1, v[i], greater<int>())-v1-1;
        cur+=tmp1[p1]-delta-v[i]-(ll)(n1-p1)*v[i];
        int p2=upper_bound(v2+1, v2+n2+1, v[i])-v2-1;
        delta+=v[i];
        cur+=tmp2[p2]-delta+v[i]-(ll)p2*v[i];
        ans=min(ans, cur);
    }
    printf("%lld", ans);

    return 0;
}
```

---

### 题解 3：题解：AT_arc194_c [ARC194C] Cost to Flip

- 作者：wjyppm1403（UID 578829）
- 发布时间：2025-10-23 18:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pefji6qs

首先考虑 $a_{i}\neq b_{i}$ 的情况，那么可以分成 $(0,1)$ 和 $(1,0)$ 的情况。最优决策下一定是先进行 $(1,0)$ 然后再进行 $(0,1)$ 的变化，即能够分成两个操作序列，一个是加入序列，一个是消除序列，先消后加。

其中 $(1,0)$ 按权值从大到小变，$(0,1)$ 按权值从小到大变。调整法，对于删除操作我们尽可能让大权值的停留时间变短，如果存在一个小数 $y$ 放在一个大数 $x$ 前面，那么这个大数会至少多贡献一次（即 $x$ 就在 $y$ 后面），且由于 $x>y$ 显然可以调整到前面更优，同理可证明加入操作。这一部分可以 $O(n\log n)$ 排序模拟即可。

接着我们考虑 $a_{i}=b_{i}$ 的情况，我们发现可以分成 $(1,0,1)$ 和 $(0,1,0)$ 的情况，即 $(\text{开始状态},\text{中间状态},\text{结束状态})$。不可能对一个数操作 3 次以上。反证法，如果那样的话要么一开始就不改变，要么就可以继续延迟中间状态下去。

$(0,1,0)$ 的情况是显然没用的，只考虑 $(1,0,1)$ 的情况即可。我们发现改变一定是 $(1,0,1)$ 中权值 $c_{i}$ 从大到小进行改变。考虑每一次改变一定改变的是一个前缀，证明考虑调整法，如果被操作使答案变小，选更大的数会更优。枚举这个前缀，每次插入操作可以 $O(\log n)$ 二分出插入进加入序列的位置和删除序列的位置，或用值域树状数组来求解这一位置均可，时间复杂度为 $O(n\log n)$。

---

### 题解 4：题解：AT_arc194_c [ARC194C] Cost to Flip

- 作者：#SUSPENDED#（UID 476487）
- 发布时间：2025-03-27 17:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ygvi0tec

# AT_arc194_c [ARC194C] Cost to Flip

### 题意

给出两个长度为 $n$ 的 $01$ 数组，其中 $A$ 串为当前数组，$B$ 为目标数组。给出代价数组 $C$。

你每次可以进行以下操作（也可以不进行），使最终得到 $A$ 与 $B$ 相等：

1. 选择一个数 $i$，对 $A_i$ 进行异或操作。

2. 总代价加上 $ {\textstyle \sum_{i=1}^{n}} [A_i=1] C_i  $。

求最小代价。

### 做法

通过观察，发现对于某一个 $A_i$，存在四种情况。

1. 若 $A_i=0,B_i=0$ 则一定不需要对其进行操作（证明显然）。

2. 若 $A_i=1,B_i=0$ 则一定要尽快把其置为 $0$，因为徒增代价显然是不利的。

3. 若 $A_i=0,B_i=1$ 则一定要把把 $A_i$ 置为 $1$ 的操作放在后面，因为过早增加代价显然也是不利的。

4. 若 $A_i=1,B_i=1$，则发现可能会出现两种情况，一种是不改变他，使其一直进行贡献，一种是把它拆成 $10+01$。

显然对这个序列可以进行排序，对结果无影响。

我们显然发现会更改的 $11$ 一定为 $11$ 中代价较大的部分。

发现 $10$ 和 $01$ 的顺序已经固定，考虑把加入 $11$ 的操作看作向这个序列插入。

显然具有单调性。可以枚举插入的位置。

---

### 题解 5：ARC194 C - Cost to Flip 题解

- 作者：dengchengyu（UID 727630）
- 发布时间：2025-03-29 17:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qjv0n5jr

## **C - Cost to Flip**

首先对于 $0\to 0$ 的不用管。而对于 $0\to 1$ 和 $1\to 0$ 可以想到排序后先做 $1\to 0$，再做 $0\to 1$，这样是最优的。证明考虑一对先做 $0\to 1$，再做 $1\to 0$，交换它们一定更优。

而发现还有一种情况，即 $1\to 1$，我们可以在开始 $1\to 0$，再在结尾 $0\to 1$，这转化成了上述两种情况。我们可以选择一些 $1\to 1$ 执行这个策略，并且我们发现一定是从大往小执行这个策略。

那么我们用树状数组维护两个序列，分别是 $0\to 1$ 和 $1\to 0$，需要维护后缀值域个数以及前缀值域和。枚举执行 $1\to 1$ 策略的前缀，往树状数组里插入和查询即可实时维护答案。

复杂度 $O(n\log n)$。

---

### 题解 6：Solution ARC194C Cost to Flip

- 作者：UniGravity（UID 582360）
- 发布时间：2025-03-10 13:20
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/e8i8o853

### 题意

给你两个长度为 $N$ 的 01 串 $A,B$。你可以进行若干次操作，每次选择 $A$ 的某一位翻转，并花费翻转后 $\sum_{i=1}^N A_iC_i$ 的代价。问将 $A$ 变成 $B$ 的最小总代价。

### 思路

考虑 $x\to y$ 表示将某一位从 $x$ 变为 $y$。则如果是 $0\to 0$ 则直接跳过。

对于 $1\to0$ 和 $0\to1$，则发现我们优先进行前者更优，这样可以使得 $1$ 的存在时间更短。

对于 $1\to0$ 内部的顺序，发现优先选择 $C_i$ 大的进行操作一定更优。$0\to 1$ 相反。实现上可以通过维护两个树状数组统计贡献。

对于 $1\to1$，我们发现有两种可能，分别是中间不进行操作和 $1\to0\to1$。发现优先通过 $0$ 中转的一定是 $C_i$ 较大的点。

考虑把通过 $0$ 中转的拆成上文的两种操作，然后分别插入即可。按 $C_i$ 排序插入，动态维护过程中的答案。需要记录 $1\to0$ 和 $0\to1$ 的贡献 $sum$，不修改的 $1\to1$ 的 $C_i$ 的总和 $cnt$ 和总共用时 $t$，则用 $sum+t\cdot cnt$ 更新答案。

时间复杂度 $O(n\log V)$。

### 代码
```cpp
const int N=200005,mx=1000000;
int n,a[N],b[N],c[N];
struct BIT{
    ll c[1000005];
    il void add(int i,ll v){for(;i<=mx;i+=(i&-i))c[i]+=v;}
    il ll qry(int i){ll a=0;for(;i;i-=(i&-i))a+=c[i];return a;}
    il ll qry(int l,int r){return qry(r)-qry(l-1);}
}bg,ed,bgc,edc;
ll sum=0,cnt1=0;int t=0;
il void addbg(int i){
    t++,sum+=bg.qry(1,c[i])+c[i]*bgc.qry(c[i]+1,mx),bg.add(c[i],c[i]),bgc.add(c[i],1);
}
il void added(int i){
    t++,ed.add(c[i],c[i]),edc.add(c[i],1),sum+=ed.qry(1,c[i])+c[i]*edc.qry(c[i]+1,mx);
}

signed main(){
    n=read();
    forto(i,1,n)a[i]=read();forto(i,1,n)b[i]=read();forto(i,1,n)c[i]=read();
    vector<pii>v;
    forto(i,1,n){
        if(a[i]==1&&b[i]==0)addbg(i);
        else if(a[i]==0&&b[i]==1)added(i);
        else if(a[i]==1&&b[i]==1)v.eb(mkp(-c[i],i)),cnt1+=c[i];
    }
    sort(v.begin(),v.end());
    ll ans=0x3f3f3f3f3f3f3f3f;
    for(pii p1:v){
        ans=min(ans,sum+cnt1*t);
        int i=p1.second;
        cnt1-=c[i],addbg(i),added(i);
    }
    ans=min(ans,sum+cnt1*t);
    printf("%lld\n",ans);
    return 0;
}
```

---

### 题解 7：题解：AT_arc194_c [ARC194C] Cost to Flip

- 作者：Missa（UID 443664）
- 发布时间：2025-04-05 11:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yek3px3h

1. 假设有操作序列，所有消去操作一定放在所有加上操作左侧。

考虑邻项交换即可，先加再减要额外付被减数的代价。

2. 所有消去的数字从大到小排列，所有加上的数从小到大排列。

注意到问题相当于 $(1, 2, 3, \dots )$ 点乘 $(\{a_{p_i}\})$，后者为 $a_i$ 的任意一个重排，即经典的排队打水问题，将大数放在前面一定更优。

因此操作序列形如：先从大到小删去很多数，再从小到大加上很多数。

3. 一个数字不会被操作三次。

加删加不如一开始就不加，删加删不如后面不加。

称 $11$ 类型为 $a_i=b_i=1$ 的数，以此类推。则 $10$ 类型的数必须被恰好删一次，$01$ 类型的数必须被恰好加入一次，$00$ 类型的数一定不会被操作，只有 $11$ 类型的数需要讨论。

4. 从大到小排列 $11$ 类型的数，被操作的是一个前缀。

如果被操作使答案变小，相当于乘一个负系数计入答案，选更大的数会更优。

因此可能成为答案的操作序列仅仅有 $O(n)$ 种，枚举需要被操作的 $11$ 类型数的前缀大小即可。

加入一个数相当于比它小的所有数都多出现一次，它本身的出现次数可以统计比它大的数的个数得到。可以用值域树状数组维护。

实现上注意是先操作再算答案，如果是加入操作，加入本身的数要多计入一次答案。

<https://atcoder.jp/contests/arc194/submissions/64486164>

---

