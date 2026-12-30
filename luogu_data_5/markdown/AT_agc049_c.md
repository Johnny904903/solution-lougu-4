# AT_agc049_c [AGC049C] Robots

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, 二分
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc049_c

## 题目描述

在数轴上有若干机器人。具体来说，对于每个 $i=0,1,2,\cdots,10^{100}$，在坐标 $i$ 处各有一台机器人，称为机器人 $i$。

有许多球，每个球上写有一个正整数。这些球的信息由长度为 $N$ 的整数列 $A$ 和 $B$ 表示。具体来说，对于每个 $i$（$1 \leq i \leq N$），有 $B_i$ 个球上写着 $A_i$。

现在，すぬけくん将进行如下操作：

- Step 1：任选 $0$ 个或多个球，将它们上面写的整数改写为 $1$ 到 $10^{100}$ 之间任意你喜欢的**正整数**。（每个球可以单独选择要改写成的整数）
- Step 2：依次吃掉所有球，吃球的顺序可以自由选择。每吃掉一个球，进行如下操作：

  - 设当前吃掉的球上写的整数为 $v$。如果机器人 $v$ 存在，则将其从当前位置移动到坐标比当前小 $1$ 的位置。如果目标位置有其他机器人，则该机器人会被销毁。（机器人 $v$ 安然无恙）

すぬけくん希望在不让机器人 $0$ 被销毁的前提下，吃掉所有的球。请你求出，为了达成目标，在 Step 1 中最少需要改写多少个球上的数字。

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $A_1$ $A_2$ $\ldots$ $A_N$ $B_1$ $B_2$ $\ldots$ $B_N$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
3
1 2 3
1 2 1
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
4
1 3 5 7
3 1 4 1
```

### 样例输出 #2

```text
0
```

## 提示

## 限制条件

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq A_1 < A_2 < \ldots < A_N \leq 10^9$
- $1 \leq B_i \leq 10^9$

## 样例解释 1

可以选择将一个写着 $2$ 的球改写为 $3$。之后，按照以下顺序吃球：

- 吃一个写着 $2$ 的球。将机器人 $2$ 从坐标 $2$ 移动到坐标 $1$。机器人 $1$ 被销毁。
- 吃一个写着 $3$ 的球。将机器人 $3$ 从坐标 $3$ 移动到坐标 $2$。
- 再吃一个写着 $3$ 的球。将机器人 $3$ 从坐标 $2$ 移动到坐标 $1$。机器人 $2$ 被销毁。
- 吃一个写着 $1$ 的球。机器人 $1$ 已经被销毁，因此什么也不做。

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解 [AGC049C] Robots

- 作者：Jsxts_（UID 94777）
- 发布时间：2023-07-12 19:34
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/yqofqrbc

有趣的思维题。

考虑不能修改时怎么吃小球最优。对于 $a_i>b_i$ 的球，怎么吃都行，于是若按 $i$ 从小到大吃掉这些球，数轴上会有若干区间的机器人报废。此时若还有 $a_i\le b_i$ 对应的机器人没有报废，那么最终一定会有一个这样的机器人踩到 $0$。

现在要做最少的操作使得不存在这样的机器人。容易发现，我们可以通过两种方法使一个球对应机器人 $i$ 满足条件：

- 在 $a_i+1$ 的位置放一个球，这样可以先让 $a_i+1$ 的机器人踩掉 $i$，这里如果有一个 $a_i\sim a_j$ 都满足 $a\le b$ 的连续段，就在 $j+1$ 放 $j-i+1$ 个球来踩这个区间。

- 将 $a_i$ 位置的球数量减少到 $a_i-1$，使得 $i$ 不会踩到 $0$。

发现第二种方法最多用一次，并且一定在一个 $a_i\le b_i$ 的机器人上用。证明：

- 若 $i,j(i<j)$ 都用方法二，显然先让 $j$ 操作 $i$ 已经被摧毁，不需要进行操作。

- 若在一个 $a_i>b_i$ 的机器人上操作，则你可以对于所有 $\le a_i-b_i$ 的 $a_j\le b_j$ 的球，对它使用方法一。这样肯定不劣于前者。

所以，我们枚举每种 $a_i\le b_i$ 的球，对它使用方法二，并对这之后的 $a_i\le b_i$ 且没有被 $a_i>b_i$ 报废的机器人使用方法一。发现方法二的球和方法一的可以共用，于是答案取最大值即可。

$a_i\le b_i$ 且没有被 $a_i>b_i$ 报废的机器人可以离散化后用差分维护。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int inf = 2e9;
const int N = 2e5;
inline int read() {
	int s = 0,f = 1;char ch = getchar();
	while (!isdigit(ch)) f = ch == '-' ? -1 : 1, ch = getchar();
	while (isdigit(ch)) s = (s << 3) + (s << 1) + ch - '0', ch = getchar();
	return s*f;
}
int n,a[N + 10],b[N + 10],c[N * 2 + 10],h[N * 2 + 10];
int main() {
	n = read();
	for (int i = 1;i <= n;i ++ ) a[i] = h[i] = read();
	int tot = n;
	for (int i = 1;i <= n;i ++ ) {
		b[i] = read();
		if (a[i] > b[i]) h[++tot] = a[i] - b[i];
	}
	sort(h + 1,h + tot + 1);
	tot = unique(h + 1,h + tot + 1) - h - 1;
	for (int i = 1;i <= n;i ++ ) {
		if (a[i] > b[i]) {
			c[lower_bound(h + 1,h + tot + 1,a[i] - b[i]) - h] ++, c[lower_bound(h + 1,h + tot + 1,a[i]) - h + 1] --;
		}
	}
	for (int i = 1;i <= tot;i ++ ) c[i] += c[i - 1];//, cout << i << ' ' << c[i] << endl;
	int tt = 0;
	for (int i = 1;i <= n;i ++ ) {
		if (!c[lower_bound(h + 1,h + tot + 1,a[i]) - h]) tt ++;
	}
	if (!tt) cout << 0, exit(0);
	int ans = tt,tt2 = 0;
	for (int i = 1;i <= n;i ++ ) {
		if (!c[lower_bound(h + 1,h + tot + 1,a[i]) - h]) tt2 ++;
		if (a[i] <= b[i]) ans = min(ans,max(tt - tt2,b[i] - a[i] + 1));
	}
	cout << ans << endl;
	return 0;
}
```

---

### 题解 2：题解：AT_agc049_c [AGC049C] Robots

- 作者：Ziziq（UID 549768）
- 发布时间：2026-01-28 21:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/115enqsq

观察性质，发现只会存在两种目的的操作。   

- 将一个球改写，放在 $i+1$ 的位置，直接销毁 $i$
- 将一种颜色的球减少至 $A_i-1$

发现第二种操作只会使用一次，使用后 $1\sim i$ 的所有球都会满足条件。

二分答案，判断 $mid$ 是否可行时，从 $N$ 到 $1$ 枚举每种颜色的球，如果可以使用二操作，直接返回；否则使用一操作，最后比较使用一操作的数量和 $mid$ 的大小关系。

```cpp
#include<bits/stdc++.h>
#define mkp make_pair
#define mkt make_tuple
using namespace std;
mt19937 engine(chrono::steady_clock().now().time_since_epoch().count());
const int inf=1e9+1;
const int MAXN=2e5+5;
int n;
int a[MAXN],b[MAXN];
bool check(int len)
{
	int lim=inf,cnt=len;
	for(int i=n;i>=1;i--) {
		if(a[i]-b[i]>=1) {
			lim=min(lim,a[i]-b[i]);
		}
		else {
			if(b[i]-a[i]+1<=len) return true;
			if(lim>a[i]) cnt--;
		}
		if(cnt<0) return false;
	}
	return true;
}
int Solve()
{
	int l=0,r=inf;
	while(l<r) {
		int mid=(l+r)>>1;
		if(check(mid)) r=mid;
		else l=mid+1;
	}
	return l;
}
int main()
{
//	freopen("bot.in","r",stdin);
//	freopen("bot.out","w",stdout);
	std::ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++) cin>>a[i];
	for(int i=1;i<=n;i++) cin>>b[i];
	cout<<Solve()<<"\n";
	return 0;
}
```

---

### 题解 3：题解：AT_agc049_c [AGC049C] Robots

- 作者：Wu_Qi_Tengteng（UID 1228966）
- 发布时间：2025-10-30 17:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/m0o61hul

你先考虑对于 $a_i>b_i$ 的点，肯定不会销到 $0$。我们称为合法点。
而对于 $a_i\le b_i$ 的点，如果没被销到，肯定会影响到 $0$。我们称为非法点。这个时候就有两种办法（分类要清晰，标准要一致）：
1. 把 $b_i$ 调整到 $a_i-1$；
2. 让 $a_i$ 后面的一个点销掉 $a_i$；
进一步的，我们发现，对于一个 $a_i\le b_i$ 的点，可以把它前面的所有点销掉，因此最多会用第一种办法调整一个点。我们可以枚举操作的哪个点，只用考虑它后面的点。

设操作的是 $u$，对于 $u$ 之后的非法点，我们先从小到大使用合法点将其销掉。如果还剩下非法点，发现我们用方法 $2$ 一定是在 $a_i+1$ 放一个点将 $a_i$ 销掉。如果用一个非法点销掉其他非法点，那么最终销掉这个非法点还更费劲。如果将一个合法点的 $b_i$ 增加去销点，也不如直接在点后放一个优秀。

假设须新放置 $t$ 个点，我们可以先用 $u$ 要调整的部分去放，然后再用 $a_i$ 本身的。

对于实现，我们对点坐标离散化，然后对于所有合法点用差分数组把它能删到的区间标记为 $1$。对于没有标记到的非法点做一个前缀和。每次去查就好了。$O(n\log n)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long 

const int N=200005;

#define a first
#define b second
int n,c[N];
pair<int,int> v[N];

signed main(){

	cin>>n;
	for(int i=1;i<=n;i++)cin>>v[i].a;
	for(int i=1;i<=n;i++)cin>>v[i].b;
	for(int i=1;i<=n;i++){
		if(v[i].a>v[i].b){
			c[lower_bound(v+1,v+n+1,(pair<int,int>){v[i].a-v[i].b,0})-v]++;
			c[i+1]--;
		}
	}
	int tot=0;
	for(int i=1;i<=n;i++){
		c[i]+=c[i-1];
		if(!c[i]&&v[i].a<=v[i].b)tot++;
	}
	if(!tot){
		cout<<"0\n";
		return 0;
	}
	int ans=tot,cnt=0;
	for(int i=1;i<=n;i++){
		if(!c[i]&&v[i].a<=v[i].b)cnt++;
		if(v[i].a<=v[i].b)ans=min(ans,max(tot-cnt,v[i].b-v[i].a+1)); 
	}
	cout<<ans<<"\n";
	return 0;
} 
```

---

### 题解 4：题解：AT_agc049_c [AGC049C] Robots

- 作者：水星湖（UID 974277）
- 发布时间：2026-03-21 12:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/q18cb61k

蓝题做 2h 如何 NOI/ll

题目说的这个过程就是，数轴上有若干个点，每个点向左移动一定的距离，每次如果移动到其他点的位置就把那个点删除。就是说要删掉所有 $a_i\le b_i$ 的点，称这种点是需要被删除的。一个点能被删掉当且仅当它后面存在一个不需要被删除的点 $j$ 满足 $a_j-b_j\le a_i$。

现在会有一些需要被删除的点删不掉的情况。可以证明答案不会超过需要被删除的但当前不能被删除的点的个数，每次考虑最后一个这样的点，如果它下一个位置没有点，直接从其中拿一个出来把它删掉即可；否则设 $x$ 删掉了下一个位置的点，令 $b_x$ 加一就可以把当前这个删掉了。因此对答案的总贡献不会超过个数。

但是答案并不是这样的点的个数，一个需要被删除但是未被删除的点也可以通过减小 $b_i$ 变成不需要被删除的点，并且可以删掉前面所有点，枚举这个点是第几个，后面点的贡献就是个数。发现枚举的这个点是减少 $b$，其他都是希望增加 $b$，这里可以用当前减少的 $b$ 抵消掉后面增加 $b$ 的一些代价。时间复杂度 $O(n)$。

感觉写了一坨，可以结合代码理解一下，看不懂可以问我/ll

```cpp
#include <bits/stdc++.h>
using namespace std;

namespace z {

#define int long long
const int N = 5e5 + 5;
int n, a[N], b[N];
bool t[N];
void main() {

    ios::sync_with_stdio(false);
    cin.tie(nullptr);cout.tie(nullptr);
    cin >> n;
    for(int i = 1; i <= n; i++)
        cin >> a[i];
    for(int i = 1; i <= n; i++)
        cin >> b[i];
    int mn = 2e9;
    for(int i = n; i >= 1; i--) {
        if(b[i] >= a[i] && mn > a[i])
            t[i] = 1;
        if(b[i] < a[i]) mn = min(mn, a[i] - b[i]);
    }
    int ans = 2e9, cnt = 0;
    for(int i = n; i >= 1; i--) if(b[i] >= a[i]) {
        int x = b[i] - a[i] + 1;
        ans = min(ans, x + max(0ll, cnt - x));
        if(t[i]) cnt++;
    }
    ans = min(ans, cnt);
    cout << ans << '\n';
}

#undef int

}


int main()
{
    z::main();
    return 0;
}
```

---

### 题解 5：题解：AT_agc049_c [AGC049C] Robots

- 作者：_32_qwq（UID 556362）
- 发布时间：2024-10-29 20:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/npj8va7i

对于本题，建议想清楚再写，不然实现难度会很高。

对于每一个 $i$，如果 $a_i>b_i$，显然可以把它们操作完。

因为一个 $i$ 扬掉的玩意一定都 $\le a_i$，所以按照 $a_i$ 升序操作就没有问题了。

同时，这样我们会扬掉一些会导致失败的 $a_i\le b_i$。

对于剩下的 $a_i\le b_i$，有如下两种方案扬掉：

- 在 $a_i+1$ 放一个把 $a_i$ 扬掉。

- 把在 $a_i$ 的球的数量调整到 $a_i-1$。

注意到第二种操作只会进行一次，因为如果调整两次的话，后面的显然可以把前面的扬掉，前面的调整就是没必要的。

然后注意到如果 $a_i\ge 2$，有 $b_i\ge a_i\ge 2$，那么 $1$ 操作直接从 $a_i$ 搞一个球出去就行了。

如果 $a_i=b_i=1$ 呢？此时 $i$ 这个球显然要么被 $2$ 操作覆盖，要么移到别的地方去，此时相当于对 $i$ 进行 $2$ 操作。因此对 $i$ 不需要进行 $1$ 操作。

所以我们不用担心 $1$ 操作的可行性问题。

还有就是注意到 $a_i>b_i$ 的部分显然不会增加或减少 $b_i$，因为上述操作后，容易发现减少 $b_i$ 去扬掉其它的是不必要的，因为 $1$ 操作本身就合法，如果增加 $b_i$ 显然不如直接进行 $1$ 操作。

实现的话建议使用倒序，因为 $2$ 操作搞完后显然要和后面的没有被扬掉的 $a_i\le b_i$ 的数量取 $\max$。同时判断一个有没有被扬掉只需要考虑和后面的 $\min\limits_{a_i>b_i}\{a_i-b_i\}$ 比较大小即可，方便计算答案。

---

