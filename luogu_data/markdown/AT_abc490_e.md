# AT_abc490_e [ABC490E] Buying in Bulk, Little by Little

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心, STL
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc490_e

## 题目描述

AtCoder のロゴ T シャツの販売会が開かれています。  
棚には T シャツを積む場所が横一列に  $ N $  か所あります。左から  $ i $  番目の場所を列  $ i $  と呼びます。列  $ i $  には T シャツが  $ A_i $  枚積まれています。

お客さんは「まとめ買い」だけができます。 $ 1 $  回のまとめ買いでは、連続する  $ 1 $  列以上  $ K $  列以下を選び、選んだ列のそれぞれから T シャツを  $ 1 $  枚ずつ取ります。ただし、選ぶ列にはどれも T シャツが  $ 1 $  枚以上残っていなければなりません。

すべての列の T シャツを取り除くのに必要なまとめ買いの回数の最小値を求めてください。

 ![AtCoderロゴグッズ スタンダードTシャツ](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc490_e/2434510b29cf5b2fe5bce826163c34c5bbdf3af208967adbf8b3356768ba7fd0.png) AtCoderロゴグッズ スタンダードTシャツ

## 输入格式

入力は以下の形式で標準入力から与えられる。

> $ N $   $ K $  $ A_1 $   $ A_2 $   $ \ldots $   $ A_N $

## 输出格式

まとめ買いの回数の最小値を  $ 1 $  行で出力せよ。

## 样例

### 样例输入 #1

```text
4 2
1 1 1 1
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
3 3
2 1 2
```

### 样例输出 #2

```text
3
```

### 样例输入 #3

```text
6 3
1 2 3 3 2 1
```

### 样例输出 #3

```text
4
```

## 提示

### Sample Explanation 1

列  $ 1, 2 $  と列  $ 3, 4 $  でそれぞれ  $ 1 $  回ずつまとめ買いすると、 $ 2 $  回ですべての T シャツを取り除くことができます。

### Sample Explanation 2

最初に列  $ 1, 2, 3 $  をまとめ買いすると、各列に残っている T シャツの枚数はそれぞれ  $ 1, 0, 1 $  枚となります。残った列  $ 1 $  と列  $ 3 $  は間に  $ 0 $  枚の列があるため一度には選べず、それぞれ  $ 1 $  回ずつ取って合計  $ 3 $  回になります。

### Constraints

- $ 1 \leq K \leq N \leq 2 \times 10^5 $
- $ 0 \leq A_i \leq 10^9 $
- $ A_i $  のうち少なくともひとつが  $ 1 $  以上である
- 入力はすべて整数

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc490_e [ABC490E] Buying in Bulk, Little by Little

- 作者：happy_zero（UID 731925）
- 发布时间：2026-12-29 11:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ced6re4q

差分一下，变成每次可以选择两个位置，前面的减一后面的加一，将整个数组变为 $0$。

正的位置尽量和负的匹配一起消掉。从前往后处理，处理到 $i$ 时，若 $>0$ 则按 $i+1\to i+k$ 的顺序优先和这里的负数消，如果还不够就挪到 $i+k$ 处（这样更容易和后面的负数消），贪心正确性易证。

实现可以直接双指针，复杂度 $O(n)$。具体见代码。

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N = 2e5 + 5; 
int a[N]; 
signed main() {
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0);
    int n, k; cin >> n >> k;
    for (int i = 1; i <= n; i++) cin >> a[i];
    for (int i = n + 1; i; i--) a[i] -= a[i - 1];
    int ans = 0;
    for (int i = 1, j = i; i <= n; i++) {
        j = max(j, i + 1); 
        while (a[i]) {
            while (j < min(i + k, n + 1) && a[j] >= 0) j++;
            if (a[j] < 0) {
                int w = min(a[i], -a[j]);
                a[i] -= w, a[j] += w, ans += w; 
            } else ans += a[i], a[j] += a[i], a[i] = 0;
        }
    }
    cout << ans << '\n';
    return 0; 
}
```

---

### 题解 2：ABC490E

- 作者：Magus（UID 701460）
- 发布时间：2026-12-29 16:43
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pj8djoty

题意就是你每次在 $A$ 上对一个长度 $\leq K$ 的区间 $-1$ 然后问你最少多少次操作可以使得 $A_i$ 全部变为 $0$。

首先你应该意识到这是一个铲雪，考虑铲雪的经典做法，用差分刻画操作。

如果你不会也没关系，具体地，操作一个区间 $[l,r]$ 相当于将差分数组 $d_i=A_i-A_{i-1}$ 中的 $d_l-1,d_{r+1}+1$，我们的目的是将差分数组中所有元素变为 $0$。

如果说没有这个长度限制那么这个就是[板子](https://www.luogu.com.cn/problem/P1969)。我们回顾板子的做法，因为差分数组满足 $\sum\limits_{i=1}^{n+1}d_i=0$，所以当没有长度限制的情况下，一个正差分 $d_l$ 一定能与一些负差分 $d_{r+1}$ 相消（即在 $A$ 上对 $[l,r]$ 操作），这样一定不劣。所以答案即为所有正差分（$d_i>0$）之和。

但是这道题加上了长度限制，于是我们对于一个正差分肯定不能想消哪个消哪个了。也就是说，一个正差分 $d_i>0$，对于所有负差分 $d_j<0$，当且仅当 $|i-j| \leq K$ 时，可以对区间 $[i,j]$ 或 $[j,i]$ 进行操作。

对于所有正差分，最后一定消成 $0$。再根据上面的性质，可以自然地想到一个贪心：从前往后若遇到正差分能匹配就匹配，若位置 $d_i$ 匹配不到负差分，说明与它距离 $\leq K$ 的负差分已经全部变为 $0$，这个时候我们应当将剩下的 $d_i$ **尽量往后放（尽量选择更长的区间进行 $-1$，因为 $[i,i+k]$ 内不存在负差分，这样一定能保证它是最优的）**。

你可以用一个滑动窗口来实现，或者直接预处理每个负差分出现的位置即可，时间复杂度线性。

赛时赋值在修改坐标后导致怒调不知道几百年，[Code](https://atcoder.jp/contests/abc490/submissions/81712879)。

---

### 题解 3：ABC490E 题解

- 作者：good163（UID 1236589）
- 发布时间：2026-12-27 11:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wkjtm7pz

神经大常线段树做法。~~不是就这题 *1453 啊？！！~~

考虑用线段树维护以位置 $i$ 开头的连续段个数，这些连续段的长度根据题意需要为 $1\sim k$ 所以只需要要求其长度不超过 $k$ 即可。

对于位置 $i$，考虑查询前面 $k-1$ 个位置的可用连续段数 $sum$。若 $sum<a_i$ 则需要 $a_i-sum$ 个以位置 $i$ 开头的连续段个数，否则能对后面造成影响的只有 $a_i$ 个因此考虑保留起始位置尽量大的位置，因此可以二分出保留区间左端点然后用线段树修改即可。

事实上二分这部分可以使用线段树二分但本人太懒了用了线段树+二分，因此时间复杂度为 $O(n \log^2 n)$。

[Submission](https://atcoder.jp/contests/abc490/submissions/81694121)

---

### 题解 4：题解：AT_abc490_e [ABC490E] Buying in Bulk, Little by Little

- 作者：WuJiaNuo19（UID 1087233）
- 发布时间：2026-12-29 14:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jew06un7

~太区了，连绿都没切掉。~

想到了贪心，但显然是完全错误的那种。

将原题转化为每次可以覆盖一个长度 $\leq k$ 的区间，使得每个点恰好被覆盖 $a_i$ 次。

我的思路卡在哪里了：没有想到可以转变成区间覆盖。

考虑一个 $i$，要么单开一段区间，要么从 $i-1$ 那边继承过来。

记处理到 $i$ 时还有 $tot$ 个可以覆盖它的区间。

如果 $a_i \leq tot$，那么就开 $a_{i}-tot$ 个新区间即可。

否则先从中选择 $a_i$ 个继承，剩下的全部得抛掉（只能恰好 $a_i$ 个）。

比较显然的是应该选择右端点小的抛掉，这个用优先队列维护一下即可。

```
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+5;
int n,k,a[N];
struct node{
	int r,cnt;
	friend bool operator<(node a,node b){
		return a.r>b.r;
	}
};
priority_queue<node>q;
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cin>>n>>k;
	for(int i=1;i<=n;++i)cin>>a[i];
	int tot=0,ans=0;
	for(int i=1;i<=n;++i){
		while(!q.empty()&&q.top().r<i){
			tot-=q.top().cnt,q.pop();
		}
		if(tot>a[i]){
			int cut=tot-a[i];
			while(1){
				auto i=q.top();q.pop();
				if(i.cnt<cut)cut-=i.cnt,tot-=i.cnt;
				else{
					q.push({i.r,i.cnt-cut});tot-=cut;
					break;
				}
			}
		}
		else{
			ans+=a[i]-tot;
			q.push({i+k-1,a[i]-tot});
			tot+=a[i]-tot;
		}
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 5：题解：AT_abc490_e [ABC490E] Buying in Bulk, Little by Little

- 作者：lhm_gdf7nh8（UID 1046421）
- 发布时间：2026-12-28 17:24
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/z7kqhhwm

# [ABC490E](https://atcoder.jp/contests/abc490/tasks/abc490_e)题解

## 思路
一次购买相当于选一个长度不超过 $K$ 的连续区间，把区间内每列高度减 $1$。

设 $dp_i$ 表示处理前 $i$ 列所需的最少购买次数。

第 $i$ 列需要被恰好覆盖 $A_i$ 次。前 $i-1$ 列已经用了 $dp_{i-1}$ 次购买，其中能直接延伸到第 $i$ 列的区间必须满足：

1. 它覆盖第 $i-1$ 列，因此最多有 $A_{i-1}$ 个；
2. 它的起点不能小于等于 $i-K$，否则长度会超过 $K$。前 $i-1$ 列相对前 $i-K$ 列多出的购买次数至多为
   $$
   dp_{i-1}-dp_{i-K}.
   $$

因此第 $i$ 列最多可以沿用

$$
c=\min\bigl(A_{i-1},\,dp_{i-1}-dp_{i-K}\bigr)
$$

个已有区间。

考虑贪心：**始终优先延续起点最晚的区间**。这样可沿用的数量正好达到上面的上界，并且不会影响前面已经完成的覆盖。

于是第 $i$ 列还需要新开

$$
\max(A_i-c,0)
$$

个区间，得到

$$
dp_i=dp_{i-1}+\max(A_i-c,0).
$$

整理可得递推

$$
dp_i=\max\left(
dp_{i-1}+\max(A_i-A_{i-1},0),\;
dp_{i-K}+A_i
\right).
$$

其中第二项在 $i>K$ 时考虑。

两式分别对应两种下界：

- 第 $i$ 列比第 $i-1$ 列高出的部分，必须新开线段；
- 对于长度不大于 $K$ 的限制，前面能复用的区间不够时，必须从第 $i$ 列新开所需。

所以这个 **优先使用起点最右的区间** 的贪心刚好能取到这两个下界的最大值，即得到的即为最优解。

时间复杂度 $O(N)$，空间复杂度 $O(N)$。

## Code
:::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=200050;
ll a[N],dp[N];
int n,k;
int main(){
  ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n>>k;
    for(int i=1;i<=n;i++){cin>>a[i];}
    for(int i=1;i<=n;i++){
        dp[i]=dp[i-1]+max(a[i]-a[i-1],0LL);
        if(i-k>=1){
            dp[i]=max(dp[i],dp[i-k]+a[i]);
        }
    }
    cout<<dp[n]<<'\n';
    return 0;
}
```
:::
[AC 记录](https://atcoder.jp/contests/abc490/submissions/81717550)

---

### 题解 6：题解：AT_abc490_e [ABC490E] Buying in Bulk, Little by Little

- 作者：Fubaogege（UID 759940）
- 发布时间：2026-12-28 20:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/d1r3b1xd

直接把自己之前的题解搬过来了

$a_i$ 表示需要加的值。

记录每个下标可以往后贡献的值，对于每个位置：

- 之前可用贡献总和 $\le a_i$。

那么这个位置需要补充 $\text{sum}-a_i$（$\text{sum}$ 见代码），并且记录这个差值为其可以往后贡献的值。

```
		ll sum=query(L,i-1);
		if(sum<=a[i]){
			add(i,a[i]-sum);ans+=(a[i]-sum);
		}
```

- 之前可用贡献总和 $>a_i$。

那么只能保留 $a_i$ 个贡献（这个位置至多加 $a_i$ 次），找到位置 $L$ 使得从 $L$ 开始的贡献刚好达到 $a_i$ 并且修改使得贡献刚好等于 $a_i$（这样就是选择了一段连续地区间 $L\sim i-1$，也就是最右边的区间，这样其产生的贡献可以最持久的贡献到后面）。

```
else{
			while(L<i&&query(L,i-1)>=a[i]){
				L++;
			}L--;
			add(L,a[i]-query(L,i-1));
		}

```
树状数组/线段树维护。

## 完整代码：
```
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const ll N=1000005;
ll n,k;
ll t1[N],t2[N],a[N];
ll w[N],tag[N],L=1,ans=0,zl=0;
void add(ll x,ll y){
	if(x)for(int i=x;i<=n;i+=(i&(-1*i)))w[i]+=y;
}
ll query(ll l,ll r){
	ll s2=0,s1=0;
	if(r!=0)for(int i=r;i;i-=(i&(-1*i)))s2+=w[i];
	if(l!=0)for(int i=l-1;i;i-=(i&(-1*i)))s1+=w[i];
	return s2-s1;
}
int main(){
	scanf("%lld %lld",&n,&k);
	for(int i=1;i<=n;i++){
		scanf("%lld",&a[i]);
	}
	for(int i=1;i<=n;i++){
		L=max(L,i-k+1);
		ll sum=query(L,i-1);
		if(sum<=a[i]){
			add(i,a[i]-sum);ans+=(a[i]-sum);
		}else{
			while(L<i&&query(L,i-1)>=a[i]){
				L++;
			}L--;
			add(L,a[i]-query(L,i-1));
		}
	}
	cout<<ans<<endl;
	return 0;
}
```

---

### 题解 7：题解：AT_abc490_e [ABC490E] Buying in Bulk, Little by Little

- 作者：Fagio（UID 1395911）
- 发布时间：2026-12-28 21:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tqo8bis4

把问题转化一下就是要用多少个长度 $\le k$ 的区间把每个点覆盖 $a_i$ 次。

这就可以想一个很简单的贪心了。

到了当前点 $i$，已经延申到了这里的区间在队列 q 里（显然 q 的大小是 $a_{i-1}$，因为上一个点被这些区间覆盖了），q 里存了点的开始位置：

- 首先把开头 $\le i-k+1$ 的区间全部弹出。
- 然后看现在有的区间个数 $c$：

  - 如果个数 $c<a_i$ 那就要新开 $a_i-c$ 个区间在 $i$ 这个点。
  - 如果个数 $c>a_i$，那就要终结一些区间，根据贪心肯定是优先终结开头越早的区间，因为这些区间对后面的贡献要更小一些。

以下是代码：

```c++
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,k,a[200005],ans;
queue<pair<int,int>>q;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n>>k;
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	int o=0;
	for(int i=1;i<=n;i++){
		while(q.size()&&q.front().first<=i-k){
			o-=q.front().second;
			q.pop();
		}
		while(q.size()&&o-q.front().second>=a[i]){
			o-=q.front().second;
			q.pop();
		}
		if(o<a[i]){
			q.push({i,a[i]-o});
			ans+=a[i]-o;
			o=a[i];
		}else if(o>a[i]){
			q.front().second=q.front().second-(o-a[i]);
			o=a[i];
		}
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 8：题解：AT_abc490_e [ABC490E] Buying in Bulk, Little by Little

- 作者：LeslieDantes（UID 677089）
- 发布时间：2026-12-28 16:35
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/0j1r7b72

前言：本文非常详细地记录了如何想到正解的思路过程，以及三种不同复杂度的做法（都给了代码）。

## 题意

给定一个长度为 $n$ 的序列，每次操作选一个长度不超过 $k$ 且全部非 $0$ 的区间，把区间所有数减 $1$，求至少需要多少次操作才能使整个序列变为全 $0$。

## 题解

我看到这道题之后想到了[积木大赛](https://www.luogu.com.cn/problem/P1969)，如果本题去掉长度最多为 $k$ 这个条件就是那道题。那题的结论对这题没有用，但是推导思路是具有启发性的，所以先说一下那道题的思路：

### 没有长度最多为 $k$ 的限制的做法

假如我们已经算出了清零前 $x$ 个位置最多需要多少操作，那么对于 $x+1$ 位置，我们**会尽量将所有在 $x$ 位置结尾的区间都延伸到 $x+1$**。这样的贪心一定是最优的，因为区间向右延伸不会改变之前的合法性，而对于 $x$ 位置，沿用之前的区间越多，需要新开始的区间越少。

所以如果 $a_x>a_{x-1}$，由于左边只有 $a_{x-1}$ 个数，最多向右延伸 $a_{x-1}$ 个区间，要新开 $a_x-a_{x-1}$ 个区间；如果 $a_x \le a_{x-1}$，全部沿用即可，不用新建，但是多余的区间也无法继续向右延伸了。

### 本题 $O(n^2)$ 做法

本题在上面的做法的基础上，要求区间长度不能超过 $k$，这本质上是要求**在 $x-k$ 及以前位置开始的区间即便可以继续向右延伸，也必须放弃**。我们还是用上面的做法从左到右拓展，但是需要记录**当前可以沿用的区间分别是从哪里开始的**，并且从 $x-k$ 及以前位置开始的必须放弃。

最关键的点在于：当前位置 $x$ 没有沿用的区间都要放弃。所以在沿用区间的数量最大的情况下，我们一定会**贪心地沿用开始位置更晚的区间**。因为沿用的区间数以及对 $x$ 位置的影响都是一样的，但是对后面位置而言，由于起始位置更靠后，更晚被淘汰，就会更优。

注意：本题中**沿用**的区间是保留的，而**不沿用**的区间是必须放弃的，这与很多经典题目有所不同，所以容易引起混淆。

所以，我们用数组存下每个位置开始的仍可以沿用的区间数，每次从后往前沿用，没有沿用的位置全部清零。如果所有可以沿用的都沿用了，但当前位置 $a_i$ 还大于 $0$，就需要从这个位置出发新建 $a_i$ 个区间。

代码如下，但是显然会 TLE：

:::info[代码]
```cpp
#include<iostream>
using namespace std;
int a[200005];
int main()
{
	int n , k; cin >> n >> k;
	for (int i = 1; i <= n; i++) scanf("%d" , &a[i]);
	long long ans = 0;
	for (int i = 1; i <= n; i++)
	{
		for (int j = i - 1; j > max(i - k , 0); j--)
		{
			if (a[i] >= a[j]) a[i] -= a[j];
			else a[j] = a[i] , a[i] = 0;
		}
		ans += a[i];
	}
	cout << ans;
	return 0;
}
```

:::

### $O(n \log^2 n)$ 做法

只需要优化暴力。我们要干的事情是：维护一个动态的数组，支持区间清零、单点修改、查询最大的 $l$ 使 $[l,x]$ 区间的数的和大于 $a_x$。

这看上去比较复杂。但是区间清零操作其实不必要，从上面暴力代码中可以看出，一个位置不管是因为小于等于 $x-k$ 了还是没有被沿用，被清零后**再也不会被访问**，所以维护指针 $p$ 表示在考虑范围内的位置的左端点，不考虑 $p$ 以前的位置；至于最后一个查询，套上一个**二分**后就是简单的区间求和。

所以可以用**树状数组**来实现这些操作。具体细节如果不清楚建议看代码的注释。

时间复杂度 $O(n \log^2 n)$，但是常数很小，完全可以通过。

:::info[代码]

一个小细节是，我们可以在树状数组的内部实现中翻转整个数组，那么所有求和操作求的就是 $[l,n]$ 的和，又由于 $[x+1,n]$ 都是 $0$，所以相当于求 $[l,x]$ 的和。这样代码简洁一些。

[通过记录](https://atcoder.jp/contests/abc490/submissions/81709020)

```cpp
#include<iostream>
using namespace std;
typedef long long ll;
int n , k , a[200005] , f[200005];
void assign(int x , int c)
{
	x = n - x + 1; // 翻转区间
	for (; x <= n + 1; x += x & -x) f[x] += c;
}
ll query(int x) // 求的其实是 [x,n] 的和
{
	x = n - x + 1;
	ll ret = 0;
	for (; x; x -= x & -x) ret += f[x];
	return ret;
}
int main()
{
	cin >> n >> k;
	for (int i = 1; i <= n; i++) scanf("%d" , &a[i]);
	ll ans = 0;
	int p = 1;
	for (int i = 1; i <= n; i++)
	{
		if (p <= i - k) p ++; // 不考虑过期的区间
		int l = p , r = i;
		while (l < r)
		{
			int mid = l + r >> 1;
			if (query(mid) <= a[i]) r = mid; // mid 到 i内的区间都沿用了还不够
			else l = mid + 1;
		}
		if (l == p) a[i] -= query(l) , ans += a[i] , assign(i , a[i]);
      // 把所有可以沿用的区间都沿用了，但还不够
		else assign(l - 1 , a[i] - query(l - 1)) , p = l - 1;
      // l 点需要特殊处理，只沿用了一部分区间，需要减去没有沿用的区间；
      // 同时 l 左边的点再也不会用，将 p 移到 l
	}
	cout << ans;
	return 0;
}

```
:::

### $O(n)$ 做法

虽然上面的做法可以通过此题（作者场上用的就是上面的方法），不过其实可以做到线性。

观察上面的做法，我们发现除了 $p$ 左边的不会再访问以外，**全部被沿用的位置的区间数量不会发生改变**。所以，我们可以用**队列**维护当前可以沿用的所有区间，具体地，用二元组 $(r,c)$ 表示在 $r$ 位置有 $c$ 个区间可以沿用。同时我们要全局记录当前总共有多少可沿用区间，那么从队头往队尾，相当于从后往前删，只要够当前 $a_i$ 沿用就尽量删。

由于每个位置最多进队一次，出队一次，所以时间复杂度 $O(n)$。

:::info[代码]{open}

[通过记录](https://atcoder.jp/contests/abc490/submissions/81735279)

```cpp
#include<iostream>
#include<queue> 
using namespace std;
typedef long long ll;
int n , k , a[200005];
struct node
{
	int r; ll c;
};
queue<node> q;
int main()
{
	cin >> n >> k;
	for (int i = 1; i <= n; i++) scanf("%d" , &a[i]);
	ll ans = 0 , s = 0;
	for (int i = 1; i <= n; i++)
	{
		while (!q.empty() && q.front().r <= i - k) s -= q.front().c , q.pop(); // 清空过期的，同时维护 s
		while (s > a[i])
		{
			if (q.front().c > s - a[i]) q.front().c -= s - a[i] , s = a[i]; // 沿用其中一部分，直接在队首减掉，不用弹出队列
			else s -= q.front().c , q.pop(); // 如果后面的足够当前位置沿用，直接删掉，弹出队列
		}
		if (s < a[i]) ans += a[i] - s , q.push({i , a[i] - s}) , s = a[i];
	}
	cout << ans;
	return 0;
}

//夹带私货：强烈推荐大家看姜文导演的7部电影，部部都是经典，尤其是《让子弹飞》《太阳照常升起》和《一步之遥》直接封神！

//夹带私货：推荐水谷（shuigu.net），相当于洛谷失传的灌水区，还有rngdle抽签、多人小游戏、全网犇犇等有趣功能！

```
:::

## 后记

从弱化问题开始一步步想到 $O(n)$ 做法，我觉得对思维的培养是很有帮助的。大家做题时也应该有将不同题目联系起来、和考虑优化已知做法的习惯。

---

### 题解 9：题解：AT_abc490_e [ABC490E] Buying in Bulk, Little by Little

- 作者：zhao_ry514114（UID 1117719）
- 发布时间：2026-12-28 11:22
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/gic7vvc5

首先考虑贪心。虽然我不知道我学弟为什么在写线段树。

可以把每次操作看成选择一个长度不超过 $K$ 的连续区间，使其中每个位置的数都减去 $1$。于是问题就变成了，使用最少的区间操作，使得每个位置 $i$ 恰好被覆盖 $A_i$ 次。

一开始想到从左向右处理，每次尽可能向右覆盖最大长度，但是这样并不一定最优，因此考虑使用队列维护当前还没有结束的区间。

设 $cnt$ 表示当前仍然能够覆盖到位置 $i$ 的区间数量，队列中记录每个起始位置以及从这个位置开始的区间数量。

每次处理一个新位置 $i$，首先需要删除已经超过长度限制的区间。对于起始位置为 $j$ 的区间，它最远只能覆盖到 $j+K-1$，因此当 $i-j\ge K$ 时，就不能继续使用了。

然后考虑当前的区间数量与 $A_i$ 的关系。

如果 $cnt<a_i$，说明当前覆盖次数不够，需要新建 $a_i-cnt$ 个区间。由于之前开始的区间都已经统计在 $cnt$ 中，而之后才开始的区间无法覆盖当前位置，因此只能从当前位置开始新建，答案增加相应的数量。

如果 $cnt>a_i$，说明有一部分区间不应该继续覆盖当前位置，需要结束其中 $cnt-a_i$ 个。

这里需要优先结束起始位置更靠前的区间，因为它们剩余的可延伸长度更短。保留起始位置更靠后的区间不会使后续更难处理。

因此直接从队头开始删除多余的区间即可。如果队头记录的区间数量不够删除，就全部删除，再继续处理下一个起始位置。

这样每次只需要维护当前还有效的区间数量，以及队列中各个起始位置对应的数量即可。

复杂度 $O(N)$。

[提交记录](https://atcoder.jp/contests/abc490/submissions/81702766)。

---

### 题解 10：题解：AT_abc490_e [ABC490E] Buying in Bulk, Little by Little

- 作者：lcliruiyan（UID 1337506）
- 发布时间：2026-12-26 22:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qqxsrlws

[题目传送门](https://www.luogu.com.cn/problem/AT_abc490_e)

## 题目传送门

首先，每个顾客都应该尽量多拿衣服，这样顾客拿的次数就会减少。由于顾客拿的衣服堆中至少要有一件衣服，所以当一个衣服堆的衣服全部被拿完之后，左端点在该堆左侧的区间全部都必须在该区间之前中止。

同时我们发现，从连续的衣服堆中拿衣服，使衣服堆恰好拿完，等价于向全部为空的衣服堆放衣服，使第 $i$ 堆恰好有 $a_i$ 件衣服。因此，题目转化为每次选择一个长度为 $[1,k]$ 的区间，将这个区间全部加 $1$，问使每个数都等于 $a$ 中对应的数所需的最少次数。

聪明的同学肯定能想到，顾客放衣服的区间应该尽量长，令其为 $k$ 即可。可以贪心地从左到右遍历衣服，对于第 $i$ 个堆，设已经放了 $pre_i$，就将第 $i$ 到 $i+k-1$ 个堆全部加上 $a_i-pre_i$。但是这个贪心策略是错的，因为当 $pre_i>a_i$ 时，无论怎么放都无法使 $pre_i=a_i$，所以还需要将左侧某些区间改为当前堆的左侧结束。

接下来依旧贪心地选择结束哪些区间。如果我们结束了一些开始位置比较早的区间，那么就意味着右侧覆盖次数减少的位置数量也比较小，对未来的损失也更小。所以我们应该结束结束位置最早的那些区间。

考虑使用一个指针 $l$ 维护最左侧能够覆盖到当前位置的区间起点，使用数组 $st_i$ 维护能覆盖到当前位置且没有被结束的区间，之后对指针进行操作，求出最终的数量即可。

## code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,k,a[200005],st[200005],ans,cur;
signed main(){
    cin>>n>>k;
    for(int i=1;i<=n;i++)
		cin>>a[i];
    int l=1;
    for(int i=1;i<=n;i++){
        while(l<=i-k){
            cur-=st[l];
            st[l]=0;
            l++;
        }
        if(cur<a[i]){
            int delta=a[i]-cur;
            st[i]+=delta;
            cur+=delta;
            ans+=delta;
        }
        else if(cur>a[i]){
            int rem=cur-a[i];
            while(rem>0){
                while(l<=i-1&&st[l]==0)l++;
                int del=min(st[l],rem);
                st[l]-=del;
                cur-=del;
                rem-=del;
                if(st[l]==0)l++;
            }
        }
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 11：AT_abc490_e

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2026-12-27 09:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/85xx0wim

这场质量好高！

相信 $n=k$ 大家都会，此时某个数 $a_i$ 能够省去的花费 $a_i-a_{i-1}$ 是全局的。但这题对于 $i$，能省去的花费 $a_i-a_{i-1}$ 的花费只能保留到 $i+k-1$，于是考虑用队列记录每一个 $i$ 能够节省的花费，同时用变量 $cover$ 记录到达 $i$ 能够省去的贡献，也就是队列中的花费之和。

此时，假设我们要算 $i$ 所增加的贡献：

- 先弹出队列中不到 $i-k+1$ 所省去的贡献，原因显然。
- 接着，如果 $cover<a_i$，说明要补上 $a_i-cover$ 的花费，同时把 $a_i-cover$ 加入队列；
- 否则，如果 $cover>a_i$，说明只能保留队列中共 $a_i$ 个省去的花费，于是贪心的，把队列头的省去的花费弹出。

以上过程能够做到最优的证明是容易的，时间复杂度 $O(n)$。

:::success[AC code]
```cpp
const int N = 2e5 + 8;
int n, k;
int a[N];
queue<PLL> q;
int main()
{
	read(n); read(k);
	ll ans = 0;
	ll cov = 0;
	rep(i, 1, n) {
		read(a[i]);	
		while(!q.empty() && q.front().fir <= i - k) cov -= q.front().sec, q.pop();
		if(cov < a[i]) {
			ans += a[i] - cov;
			q.push(mkp(i, a[i] - cov));
			cov = a[i];
		}
		else if(cov > a[i]) {
			ll tmp = cov - a[i];
			cov = a[i];
			while(!q.empty() && tmp) {
				int awa = q.front().sec;
				if(tmp >= awa) tmp -= awa, q.pop();
				else q.front().sec -= tmp, tmp = 0;
			}
		}
	}
	print(ans);
	return 0;
}

```
:::

---

### 题解 12：【贪心、滑动窗口】ABC490E

- 作者：WanderOvO（UID 158879）
- 发布时间：2026-12-27 19:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8wrq45hp

# 【贪心、滑动窗口】ABC490E

本题解使用 AI 进行了查错和表达润色。

## 题意

有 $n$ 列衣服，第 $i$ 列有 $a_i$ 件。每次可以选择一个长度不超过 $k$ 的连续区间，要求区间内每列都还有衣服，然后从每列各拿走一件。

问最少需要多少次操作才能把所有衣服拿完。

## 思路

赛时做这个题时联想到很多别的题。

倘若没有区间长度不超过 $k$ 的限制，就是 [NOIP 2018 铺设道路](https://www.luogu.com.cn/problem/P5019) 或者 [CF1400E](https://codeforces.com/problemset/problem/1400/E)，只要每次取连续最长的非零段贪心操作就是最优的，加速的话就是每次直接操作这个区间的区间最小值次，然后从最小值处劈开左右递归。

现在有了长度限制，我们可能没法选 $[1, n]$ 整个区间了。那我们换个角度，考虑从左往右做。

每次操作相当于选了一个区间。只要每个位置 $i$ 恰好被 $a_i$ 个区间覆盖，按任意顺序执行这些操作都可以。毕竟在拿走第 $a_i$ 件衣服之前，这一列一定还有衣服。

先看 $a_1$，显然必须有 $a_1$ 次操作的左端点是 $1$。至于这些操作的右端点在哪儿，我们可以先不管。

再看 $a_2$，假如 $k \ge 2$，刚才这 $a_1$ 次操作都可以延伸到位置 $2$。如果 $a_1 < a_2$，就算全延伸过来也还差 $a_2-a_1$ 次，只好从位置 $2$ 新开这么多次操作。如果 $a_1 > a_2$，那就只能让其中的 $a_2$ 次操作延伸过来，剩下的都在位置 $1$ 结束。

以此类推，考虑到位置 $i$ 时，我们先看之前覆盖了 $i-1$ 的操作中，还有多少次能延伸到 $i$。设某次操作的左端点为 $l$，如果

$$
i-l+1>k
$$

也就是 $l \le i-k$，这次操作就不能再往右延伸了，不然长度限制就爆了。把这些操作去掉，设还剩 $cnt$ 次操作。

- 如果 $cnt < a_i$，就把这 $cnt$ 次操作都延伸过来，再新增 $a_i-cnt$ 次以 $i$ 为左端点的操作。
- 如果 $cnt = a_i$，恰好够用，全部延伸过来即可。
- 如果 $cnt > a_i$，就得挑出 $cnt-a_i$ 次操作，让它们在 $i-1$ 处结束。

这里有两个问题还需要讨论：

**能延伸过来的操作，为什么要尽量用？**

可能会想，干脆让某次旧操作在 $i-1$ 处结束，重新从 $i$ 开一次操作，这样新开的操作能往右走得更远。

假设新开的操作选了 $[i,r]$。既然旧操作还能往右延伸一位，我们就让它多管一个位置 $i$，把新操作改成 $[i+1,r]$。每个位置被操作的次数都没变，两个区间的长度也都合法。如果 $r=i$，连这次新操作都省了。

所以，只要还有旧操作能延伸过来，就没必要为了覆盖位置 $i$ 而提前开新操作。

**如果能延伸过来的操作太多了，应该淘汰哪些？**

举个例子，$k=3$，$a=[1,2,1,1]$。处理完前两个位置，我们手里有两次操作，左端点分别是 $1$ 和 $2$。到了位置 $3$，只能留一个了。

- 如果留下从 $1$ 开始的操作，它到 $3$ 就用满了，到了 $4$ 还得新开一次。
- 如果留下从 $2$ 开始的操作，它恰好还能管到 $4$，总共两次操作就够了。

所以猜测我们应该**优先淘汰左端点小的操作**。

一般地，设两次操作的左端点分别为 $l_1 < l_2$。假如我们让前者一直延伸到 $r$，而后者在 $i-1$ 处结束，其中 $r \ge i$，那么可以把

$$
[l_1,r],\quad [l_2,i-1]
$$

换成

$$
[l_1,i-1],\quad [l_2,r].
$$

每个位置被覆盖的次数都没变，两个新区间又都包含在原来的 $[l_1,r]$ 里，自然不会超长。这样就把左端点更大的操作留了下来。

这两种调整都不会改变前 $i-1$ 个位置的决策，也不会增加操作次数。于是从左往右，每一步都可以把一个最优方案调整成我们贪心选的样子。

下面就很好维护了。我们每次新增操作时，左端点都是当前的 $i$，而无论是长度超限，还是操作太多需要淘汰，都是从左端点最小的开始删，用一个普通队列即可。

注意 $a_i$ 可以达到 $10^9$，不能一次操作入队一次。我们把左端点相同的操作合在一起，往队列里放一个二元组 $(l,c)$，表示还有 $c$ 次操作的左端点为 $l$。每次新增多少次操作，就给答案加上多少。

每个位置至多入队一批操作，每批操作至多出队一次。淘汰多余操作时，如果只删掉了队头的一部分，那么这一次就已经删够了，所以每个位置至多发生一次这样的操作，所以复杂度是正确的。

时间复杂度 $O(n)$。

使用类似技巧的题目还有 [ARC166D](https://atcoder.jp/contests/arc166/tasks/arc166_d)，前段时间做过，所以本题很快就想到做法了。

## 代码

:::info[code]
```cpp
#include <bits/stdc++.h>

#define x first
#define y second

using namespace std;

typedef long long LL;
typedef pair<int, int> PII;
typedef pair<LL, LL> PLL;

const int N = 2e5 + 10;

int n, k;
LL a[N];

void solve() {
    cin >> n >> k;
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
    }

    queue<PLL> q;
    LL ans = 0, cnt = 0;
    for (int i = 1; i <= n; i++) {
        while (!q.empty() && q.front().x <= i - k) {
            cnt -= q.front().y;
            q.pop();
        }

        while (cnt > a[i]) {
            LL t = min(cnt - a[i], q.front().y);
            cnt -= t;
            q.front().y -= t;
            if (!q.front().y) {
                q.pop();
            }
        }

        if (cnt < a[i]) {
            q.push({i, a[i] - cnt});
            ans += a[i] - cnt;
            cnt = a[i];
        }
    }

    cout << ans << "\n";
}

int main() {
    #ifdef LOCAL_TEST
    freopen("in.txt", "r", stdin);
    freopen("out.txt", "w", stdout);
    #endif

    ios::sync_with_stdio(false);
    cin.tie(0);

    int T = 1;
    while (T--) {
        solve();
    }

    return 0;
}
```
:::

---

