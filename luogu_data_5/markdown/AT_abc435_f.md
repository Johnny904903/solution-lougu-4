# AT_abc435_f [ABC435F] Cat exercise

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 笛卡尔树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc435_f

## 题目描述

有 $N$ 个猫塔从左到右排列成一排，第 $i$ 个猫塔（$1\leq i\leq N$）的高度为 $P_i$。
这里，$(P_1,P_2,\ldots,P_N)$ 是 $(1,2,\ldots,N)$ 的一个排列。
第 $i$ 个猫塔和第 $j$ 个猫塔之间的距离定义为 $|i-j|$。

有一只猫，最初在高度为 $N$ 的猫塔顶上。
高桥想让这只猫锻炼身体，于是反复选择并移除一些猫塔。

当高桥移除一个猫塔时，猫的动作如下：

- 如果猫不在被移除的猫塔上，猫不会移动。
- 如果猫在被移除的猫塔上，并且该塔的左或右相邻猫塔至少有一个仍然存在，则猫会移动到（从被移除塔开始，仅可以通过相邻走到达的）所有当前连通的猫塔中高度最高的那个塔（不包括被移除的塔）。此时，猫会移动的距离等于移动前后的塔的编号之差的绝对值（与塔的高度无关）。
- 如果猫在被移除的猫塔上，并且该塔没有相邻塔存在，则猫会直接跳进高桥的怀里，锻炼就此结束。在这种情况下猫不会移动。

这里，被移除猫塔后，其间的空隙不会被填补。也就是说，初始时左数第 $i$ 个猫塔的相邻塔只有第 $i-1$ 个和第 $i+1$ 个（若存在），并且移除其它猫塔后这些相邻关系不会改变，永远不会由于其它猫塔被移除而成为新的相邻关系。

请你求出在锻炼结束前，猫最多能走的总距离是多少。

## 输入格式

输入从标准输入获得，格式如下：

> $N$ $P_1$ $P_2$ $\cdots$ $P_N$

## 输出格式

输出猫在锻炼结束前最多能走的总距离。

## 样例

### 样例输入 #1

```text
5
5 3 4 1 2
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
3
1 3 2
```

### 样例输出 #2

```text
1
```

## 提示

## 样例解释 1

初始时猫塔的高度从左到右分别为 $5,3,4,1,2$。
下面称左数第 $i$ 个猫塔为第 $i$ 号塔（$1\leq i\leq 5$）。
起始时，猫在第 $1$ 号塔（高度 $5$）上。

如果高桥按顺序移除 $1,2,3,5,4$ 号塔，则猫的移动如下：

- 第一次移除塔 $1$，可以通过相邻连接（不经过 $1$ 号塔）到达的塔有 $2,3,4,5$，其中最高的是 $3$ 号塔（高度 $4$），猫移动到塔 $3$。猫走的距离为 $|1-3|=2$。
- 移除塔 $2$，猫不在其上，不移动。
- 移除塔 $3$，可以通过相邻把猫带到 $4$ 号或 $5$ 号塔（不包括 $3$ 号）。其中，$5$ 号塔高度 $2$，高于 $4$ 号塔。猫移动到 $5$ 号塔，距离为 $|3-5|=2$。
- 移除塔 $5$，猫被带到 $4$ 号塔，距离 $|5-4|=1$。
- 移除塔 $4$，猫已到尽头，跳进高桥怀里，锻炼结束。

最终，猫总共移动了 $2+2+1=5$，不存在移动距离超过 $5$ 的方案，因此输出 $5$。

## 样例解释 2

初始时猫塔的高度从左到右为 $1,3,2$。
左数第 $i$ 个塔记为第 $i$ 号塔。
猫初始在第 $2$ 号塔（高度 $3$）。

若高桥移除 $2,3$ 号塔，猫的移动如下：

- 移除塔 $2$，剩下塔 $1$ 和塔 $3$。猫会去最高的 $3$ 号塔，上下移动距离为 $|2-3|=1$。
- 移除塔 $3$，猫直接跳进高桥怀里。

此时，猫移动的总距离为 $1$，且这是最大值。

注意，移除 $2$ 号塔后，$1$ 号和 $3$ 号塔并不因为 $2$ 号塔被移除而变为相邻。

## 数据范围

- $1\leq N\leq 2\times 10^5$
- $(P_1,P_2,\ldots, P_N)$ 是 $(1,2,\ldots,N)$ 的一个排列。
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 19 篇，已抓取 19 篇）

### 题解 1：题解：AT_abc435_f [ABC435F] Cat exercise

- 作者：fish_love_cat（UID 754021）
- 发布时间：2025-12-07 11:01
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/fn4jzlxn

当成树做的当真是贺的[原题](https://www.luogu.com.cn/problem/P9352)吧？

出题人的母亲消失了，日本 OJ 搬 JOI 赛题，有效区分国籍。

---

考虑把猫猫所在点吃掉。

显然的往左或往右跑另一边就报废了。

于是我们钦定一个方向以后可以肆意破坏另一边的东西。

只要破坏相邻节点，那么猫猫就一定不会往该方向跑。

于是也就意味着一定有办法让猫猫往预期的方向跑。

我们其实还需要论证吃掉猫猫所在点前破坏所钦定方向上的点一定不优。

如果把原先要去的点砍没了，那么显然变劣。

如果没有，那么显然可以先把猫猫吃了，然后再砍这个点。

于是不妨先不搞这个方向上的点。

那么每一个区间都是完整的，于是就可以对左右区间进行分治了。

直接搜，考虑到总共只会删去 $n$ 个点，因此时间复杂度仍然是线性的。

对于每个区间，我们还需要确定这个区间的最大值的位置。

上个 ST 表即可，时间复杂度 $O(n\log n)$。

```cpp
#include<bits/stdc++.h>
#define mod 998244353
#define int long long
using namespace std;
int a[200005];
int st[200005][25];
int id[200005];
int Q(int l,int r){
    int x=log2(r-l+1); 
    return max(st[l][x],st[r-(1<<x)+1][x]); 
}
int dfs(int x,int l,int r){
    if(l>=r)return 0;
    int L=id[Q(l,x-1)];
    int R=id[Q(x+1,r)];
    return max(x-L+dfs(L,l,x-1),R-x+dfs(R,x+1,r));
}
void solve(){
    int n;
    cin>>n;
    for(int i=1;i<=n;i++)
    cin>>a[i],st[i][0]=a[i],id[a[i]]=i;
    for(int i=1;i<=20;i++)
    for(int j=1;j+(1<<i)-1<=n;j++)
    st[j][i]=max(st[j][i-1],st[j+(1<<(i-1))][i-1]);
    cout<<dfs(id[n],1,n);
}
signed main(){
    int t=1;
    // cin>>t;
    while(t--)solve();
    return 0;
}
//「呃……那个，该怎么说才好。」

// 少年威廉红着脸背过脸去，然后小声地嘀咕：

//「谢谢……你？」

// 他不知为何用疑问句表达了感谢。
```

---

然后那道原题是树形的加强版。

其实赛时看到这题以后想了个口胡。

推广这题的做法，我们钦定最大值为根，然后把根毙掉以后获得若干个子树，每个子树内找到最大值，以这个为新的根跑分治。

于是只需要用一个树剖状物维护子树最大值的位置即可。

要带修，因为原树中最大值并不是根，所以我们要把最大值的子树全部赋值为极小值然后求不在它子树内那个连通块的最大值。

于是就做完了？我不知道，没写。

不想写树剖，题解区里没这个做法，要是假了或者真是对的跟我说一声 /kel

---

### 题解 2：题解：AT_abc435_f [ABC435F] Cat exercise

- 作者：TH911（UID 967959）
- 发布时间：2025-12-07 11:11
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/ex7p1jsl

> [题目传送门](https://www.luogu.com.cn/problem/AT_abc435_f)
>
> [广告](https://www.cnblogs.com/TH911/p/-/ABC435#f)

记 $a_i$ 为原题中 $P_i$。

显然，移走猫所在的塔更优。

容易想到，塔 $i$ 被删除后，只能移动到左边或者右边。因此完全等价于把剩下的另一段前缀/后缀全部删除。

因此可以想到这就是把整个序列建成一棵二叉树，删除一个塔就相当于走入一棵子树（删除另一棵子树）。

因此设 $\textit{dp}_x$ 为从 $x$ 开始走的答案。记 $l,r$ 分别为 $x$ 的左右子节点，则有：

$$
\textit{dp}_x=\max(\textit{dp}_l+\vert x-l\vert,\textit{dp}_r+\vert x-r\vert)
$$

之后考虑如何建树是合法的。每次必须跳到最高的塔，等价于要求树根的 $a$ 最大，即大根堆。并且下标应当满足 BST 性质，这就是一棵笛卡尔树。

时间复杂度 $\mathcal O(n)$。

```cpp
//#include<bits/stdc++.h>
#include<algorithm>
#include<iostream>
#include<cstring>
#include<iomanip>
#include<cstdio>
#include<string>
#include<vector>
#include<cmath>
#include<ctime>
#include<deque>
#include<queue>
#include<stack>
#include<list>
using namespace std;
typedef long long ll;
constexpr const int N=2e5;
int n,a[N+1],lChild[N+1],rChild[N+1];
ll dfs(int x){
	ll ans=0;
	if(lChild[x]){
		ans=max(ans,abs(x-lChild[x])+dfs(lChild[x]));
	}
	if(rChild[x]){
		ans=max(ans,abs(x-rChild[x])+dfs(rChild[x]));
	}
	return ans;
}
int main(){
	/*freopen("test.in","r",stdin);
	freopen("test.out","w",stdout);*/
	
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	vector<int>s;
	for(int i=1;i<=n;i++){
		int pl=0;
		while(s.size()&&a[s.back()]<a[i]){
			pl=s.back();
			s.pop_back();
		}
		if(pl){
			lChild[i]=pl;
		}
		if(s.size()){
			rChild[s.back()]=i;
		}
		s.push_back(i);
	}
	cout<<dfs(s.front())<<'\n';
	
	cout.flush();
	 
	/*fclose(stdin);
	fclose(stdout);*/
	return 0;
}
```

---

### 题解 3：AT_abc435_f

- 作者：jojo222（UID 1046434）
- 发布时间：2025-12-07 06:53
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/5utb87ex

$85$ 秒内损失了整整 $550$ 分真是一个奇迹。    
警示后人：不开 ll 见祖宗，不开 ll 见祖宗，不开 ll 见祖宗。
### 思路
事实上，我们可以直接 DFS。

设 DFS 传参 $l,r,p,s$，代表还有 $[l,r]$ 是联通的，位置是 $p$，已经移动了 $s$ 格。

先将这个状态和 $ans$ 比较最大值，接着有两个方案：
- 往左跳，把左边区间拆了。此时区间已经剩下 $[l,p-1]$，跳到的位置是新区间最大值所在的位置 $nxt$，多移动了 $p-nxt$ 格。
- 往右跳，把右边区间拆了。此时区间已经剩下 $[p+1,r]$，跳到的位置是新区间最大值所在的位置 $nxt$，多移动了 $nxt-p$ 格。

一开始的区间是 $[1,n]$，猫在 $n$ 所在的位置，已经移动了 $0$ 格。

ST 表用来求区间最大值，$a$ 的逆映射数组求一个数所在的位置。

时间复杂度 $O(n\log n)$。
### 贪心证明
为什么跳到一个区间就把另一个区间拆了？因为只跳不拆也回不去，而且会影响大区间最大值。

为什么跳到一个区间要跳到最大值？   
假设有一个最优非最大值下标 $nxt_2$，显然要先把 $nxt$ 拆了。
- $nxt$ 在 $p$ 和 $nxt_2$ 中间，根本跳不过去。
- $nxt_2$ 在 $p$ 和 $nxt$ 中间，既然 $nxt$ 跳不跳都要拆了，那么从 $nxt$ 绕远路一定比直接跳到 $nxt_2$ 更优。
### 代码
```cpp
int n, a[200005], b[200005], f[200005][20];
ll ans;
int mx(int l, int r)
{
	int ans = 0;
	for(int i = 19; i >= 0; i--)
		if(l + (1 << i) - 1 <= r) ans = max(ans, f[l][i]), l += 1 << i;
	return ans;
}
void dfs(int l, int r, int p, ll s)
{
	ans = max(ans, s);
	int nxt;
	if(l < p) nxt = b[mx(l, p-1)], dfs(l, p-1, nxt, s + p - nxt);
	if(p < r) nxt = b[mx(p+1, r)], dfs(p+1, r, nxt, s + nxt - p);
}
int main()
{
	read(n), readArr(a, n);
	rep(i, 1, n) f[i][0] = a[i];
	rep(j, 1, 19) for(int i = 1; i + (1 << j) - 1 <= n; i++)
		f[i][j] = max(f[i][j-1], f[i + (1 << (j-1))][j-1]);
	rep(i, 1, n) b[a[i]] = i;
	dfs(1, n, b[n], 0);
	write(ans);
	return 0;
}
```

---

### 题解 4：题解：AT_abc435_f [ABC435F] Cat exercise

- 作者：guoguo160（UID 1128559）
- 发布时间：2025-12-07 17:26
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/up17zuf7

# Atcoder abc435 F题题解 题解

## 思路

我们浅显的想一想，如果我们不动当前的最大值的塔，那么猫肯定不会有任何的移动。所以，我们肯定是通过删除最高的塔，使得猫进行一个移动。

那么问题就来了，我们是每次就必须删除最高的塔吗？

显然不是，手动模拟一下样例就可以发现是不对的。

我们继续发掘题目的性质。

看到区间问题，想到以下的方法：

- 前缀相减
- 线段树
- **分治**

我们采用类似于分治的思想，把这个区间按照最大值的位置分成两段，因为割裂掉这个位置，我们就把这个区间分成了互不相关的两段，也就是左边和右边是无法互相到达的。

但是我们可以通过一些手段，使得这只猫走到我们想走的地方。

很简单，因为我们每次处理的区间是一个完整的区间，也就是还没有任何的数被割裂开，于是我们可以删除这个分割点左右的两个点（此处排除分割点在区间左边或者右边的特殊情况），使得这只猫只能往左边或者是往右边走。

## 代码与优化

我们先简单模拟一下这个操作。

::::error[Wrong Code]
```cpp
#include <bits/stdc++.h>

#define il inline

using namespace std;

typedef long long ll;

const int N = 2e5 + 10;

int n;
int p[N];

il ll merge(int l, int r) {
    if (l == r) {
        return 0;
    }
    int maxv, maxp;
    maxv = maxp = 0;
    for (int i = l; i <= r; ++i) {
        if (p[i] >= maxv) {
            maxv = p[i];
            maxp = i;
        }
    }
    int lft_maxv = 0, lft_maxp = 0;
    for (int i = l; i <= maxp - 1; ++i) {
        if (p[i] >= lft_maxv) {
            lft_maxv = p[i];
            lft_maxp = i;
        }
    }
    int rgt_maxv = 0, rgt_maxp = 0;
    for (int i = maxp + 1; i <= r; ++i) {
        if (p[i] >= rgt_maxv) {
            rgt_maxv = p[i];
            rgt_maxp = i;
        }
    }
    int l_weight = maxp - lft_maxp;
    int r_weight = rgt_maxp - maxp;
    if (lft_maxp == 0) {
        return merge(maxp + 1, r) + r_weight;
    } 
    if (rgt_maxp == 0) {
        return merge(l, maxp - 1) + l_weight;
    }
    return max(merge(l, maxp - 1) + l_weight, merge(maxp + 1, r) + r_weight);
}

signed main() {
    ios::sync_with_stdio(false);
    cin.tie(0);cout.tie(0);
    cin >> n;
    for (int i = 1; i <= n; ++i) {
        cin >> p[i];
    }
    cout << merge(1, n) << "\n";
}
```
::::

::::info[面临的问题]
详细可见[这里](https://atcoder.jp/contests/abc435/submissions/71515885)。

很容易发现，它超时了。

为什么呢？因为出题人可以构造毒瘤数据，把最大值放在头上或者是尾上，使得这个东西退化为近似 $O(n^2)$。

并且发现，瓶颈在于求最大值的部分。

这是很重要的，因为我们求的是一个区间的最大值还有他的位置。

这个东西可以用线段树或者是 ST 表维护。

ST 表查询较快，常数极小，相对于线段树的优势还是比较明显的。

所以，重新实现一下，加一部分 ST 表的代码。
::::

::::success[Accepted Code] 
```cpp
#include <bits/stdc++.h>

#define il inline

#define PII pair<int,int>

#define mkp make_pair

using namespace std;

typedef long long ll;

const int N = 2e5 + 10;

int n;
int p[N];
int st[N][20];
int pla[N][20];

int get_mx(int l, int r) {
    if (l > r) {
        return 0;
    }
    int len = r - l + 1;
    int k = __lg(len);
    int l_wg = st[l][k];
    int r_wg = st[r - (1ll << k) + 1][k];
    int l_p = pla[l][k];
    int r_p = pla[r - (1ll << k) + 1][k];
    if (l_wg < r_wg) {
        return r_p;
    }
    else {
        return l_p;
    }
}

il ll merge(int l, int r) {
    if (l == r) {
        return 0;
    }
    int maxp = get_mx(l, r);
    int lft_maxp = get_mx(l, maxp - 1);
    int rgt_maxp = get_mx(maxp + 1, r);
    int l_weight = maxp - lft_maxp;
    int r_weight = rgt_maxp - maxp;
    if (lft_maxp == 0) {
        return merge(maxp + 1, r) + r_weight;
    } 
    if (rgt_maxp == 0) {
        return merge(l, maxp - 1) + l_weight;
    }
    return max(merge(l, maxp - 1) + l_weight, merge(maxp + 1, r) + r_weight);
}

signed main() {
    ios::sync_with_stdio(false);
    cin.tie(0);cout.tie(0);
    cin >> n;
    for (int i = 1; i <= n; ++i) {
        cin >> p[i];
        st[i][0] = p[i];
        pla[i][0] = i;
    }
    for (int j = 1; j < 20; ++j) {
        for (int i = 1; i + (1ll << j) - 1 <= n; ++i) {
            int l_son_wg = st[i][j - 1];
            int r_son_wg = st[i + (1ll << (j - 1))][j - 1];
            int l_p = pla[i][j - 1];
            int r_p = pla[i + (1ll << (j - 1))][j - 1];
            if (l_son_wg > r_son_wg) {
                st[i][j] = l_son_wg;
                pla[i][j] = l_p;
            }
            else {
                st[i][j] = r_son_wg;
                pla[i][j] = r_p;
            }
        }
    }
    cout << merge(1, n) << "\n";
}
```
::::

---

### 题解 5：题解：AT_abc435_f [ABC435F] Cat exercise

- 作者：Taikoier_Ura（UID 1401095）
- 发布时间：2025-12-07 17:17
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/vj42iw4e

## 说在前面

前置芝士：ST 表，分治。

~~我真的是因为脑抽了变量没赋初始值没有调出来。~~

## 题目分析

首先我们总结一下屎山题面说了个啥：

- 有一只猫在高度为 $n$ 的点上，然后现在每次可以选择把这只猫左边的点全部删掉或者把右边的点全部删掉，然后猫移动到剩下的点中高度最高的那一个点。问怎样才能使得猫移动的距离总和最大，求这个最大值。

我们注意到，猫每次只能往左边或者右边走，不能左右来回，所以，整个问题可以分成两半：往左走和往右走。并且这两段不会互相影响，即：每个子问题都是独立的。

我们可以分别求出在左边和在右边走的最大值是多少，然后我们需要从中间走到左边或者右边的最高的点。所以我们的答案就是：
$$
\max(lans + |mid - lmx|,rans+|mid-rmx|)
$$

这里的 $lans,rans$ 分别代表在左右两边内部分别走的最大值，$lmx, rmx$ 分别代表左右两边最高的点在哪个位置。

给一个图，清晰一点：

![](https://cdn.luogu.com.cn/upload/image_hosting/a8q2ylet.png)

查区间最大值可以使用 ST 表，这里不再赘述。

## 注意事项

1. 开 `long long`。
2. 要注意最大值的存在性。（即当前 $mid$ 为最左边或者最右边的点）

## 时间复杂度证明：

递归部分是 $O(n)$ 的，因为我们只会遍历每个位置一次；ST 表预处理为 $O(n \log n)$，查询 $O(1)$。总时间复杂度 $O(n\log n)$。

## 完整代码

:::success[AC 代码]
```cpp
#include <bits/stdc++.h>

#define int long long
#define endl "\n"

using namespace std;

namespace zcq_qwq {
    const int N = 2e5 + 5;

    int a[N], st[N][21], qp[N];
    
    int n;
    
    void init() {
        qp[1] = 0;
        for (int i = 2; i <= n; i++) {
            qp[i] = qp[i >> 1] + 1;
        }                                     
        for (int i = 1; i <= n; i++) {   
            st[i][0] = i;
        }
        for (int j = 1; (1 << j) <= n; j++) {
            for (int i = 1; i + (1 << j) - 1 <= n; i++) {
                int x = st[i][j - 1];
                int y = st[i + (1 << (j - 1))][j - 1];
                if (a[x] > a[y]) {
                    st[i][j] = x;
                } else {
                    st[i][j] = y;
                }
            }
        }
    }

    int ask(int l, int r) {
        if (l > r) return 0;
        int k = qp[r - l + 1];
        int x = st[l][k];
        int y = st[r - (1 << k) + 1][k];
        return (a[x] > a[y] ? x : y);
    }

    int solve(int l, int r) {
        if (l > r) return 0;
        int mid = ask(l, r);
        int lans = solve(l, mid - 1);
        int rans = solve(mid + 1, r);
        int lmx = ask(l, mid - 1);
        int rmx = ask(mid + 1, r);
        int lh = lmx ? a[lmx] : 0;
        int rh = rmx ? a[rmx] : 0;
        int ans = 0;
        if (lmx) {
            ans = max(ans, abs(mid - lmx) + lans);
        }
        if (rmx) {
            ans = max(ans, abs(mid - rmx) + rans);
        }
        return ans;
    }

    void main() {
        cin >> n;
        for (int i = 1; i <= n; i++) {
            cin >> a[i];
        }
        init();
        int ans = solve(1, n);
        cout << ans << endl;
    }
}

signed main() {
    zcq_qwq::main();
    return 0;
}
```

:::

## 说在后面

若代码、思路讲解有误，欢迎提出！

---

### 题解 6：题解：AT_abc435_f [ABC435F] Cat exercise

- 作者：DoubleQLzn（UID 953149）
- 发布时间：2025-12-07 10:26
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1fsikyss

**【线段树优化 dp】做法，相对思维难度较低。**

我们注意到猫只会从高的点跳到矮的点，因此设计 $dp_i$ 表示跳到 $i$ 的最大价值。如果 $j$ 可以跳到 $i$，令 $a_i=x$ 则 $p_x=i$，则若 $p_j<p_i$，需要满足：
$$
i>\max_{k=p_j+1}^{p_i} a_k
$$
否则若 $p_i<p_j$，则：
$$
i>\max_{k=p_i+1}^{p_j}a_k
$$
令 $(i,j)$ 可以转移时 $[i,j]=1$，否则 $[i,j]=0$。

则有转移方程：
$$
dp_i=\max_{k=i+1}^n [i,j]dp_k+|p_i-p_k|
$$
随后我们考虑分类讨论 $p_i<p_k$ 的情况与 $p_i>p_k$ 的情况：

我们注意到 $dp_k$ 可以转移到的 $i$ 即 $[k,i]=1$ 是可以表示的，我们用单调栈维护在 $a_{p_k}$ 左边第一个大于其的位置 $f1$ 和右边第一个大于其的元素 $f2$。则我们可以考虑主动转移，将 $dp_i$ 转移到 $[f1,f2]$，不难发现转移方程中：

- 若 $p_i<p_k$，则 $dp_i+p_k-p_i$ 中，$dp_k+p_k$ 需要最大化。
- 若 $p_i>p_k$，则 $dp_i+p_i-p_k$ 中，$dp_k-p_k$ 需要最大化。

由此维护 $dp_k+p_k$ 与 $dp_k-p_k$，使用线段树维护动态规划即可。

时间复杂度 $O(n\log n)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int a[1000005], f1[1000005], f2[1000005], p[1000005];
int t[4000005], lazy[4000005];
int t2[4000005], lazy2[4000005];
int dp[1000005];
int n;
void push_down(int p) {
	if (lazy[p] != -1e18) {
		t[p * 2] = max(t[p * 2], lazy[p]);
		t[p * 2 + 1] = max(t[p * 2 + 1], lazy[p]);
		lazy[p * 2] = max(lazy[p * 2], lazy[p]);
		lazy[p * 2 + 1] = max(lazy[p * 2 + 1], lazy[p]);
		lazy[p] = -1e18;
	}
}
void push_down2(int p) {
	if (lazy2[p] != -1e18) {
		t2[p * 2] = max(t2[p * 2], lazy2[p]);
		t2[p * 2 + 1] = max(t2[p * 2 + 1], lazy2[p]);
		lazy2[p * 2] = max(lazy2[p * 2], lazy2[p]);
		lazy2[p * 2 + 1] = max(lazy2[p * 2 + 1], lazy2[p]);
		lazy2[p] = -1e18;
	}
}
void build(int p, int l, int r) {
	t[p] = -1e18;
	lazy[p] = -1e18;
	t2[p] = -1e18;
	lazy2[p] = -1e18;
	if (l == r) return;
	int mid = (l + r) / 2;
	build(p * 2, l, mid);
	build(p * 2 + 1, mid + 1, r);
}
void update(int p, int l, int r, int ql, int qr, int val) {
	if (ql <= l && r <= qr) {
		t[p] = max(t[p], val);
		lazy[p] = max(lazy[p], val);
		return;
	}
	push_down(p);
	int mid = (l + r) / 2;
	if (ql <= mid) update(p * 2, l, mid, ql, qr, val);
	if (qr > mid) update(p * 2 + 1, mid + 1, r, ql, qr, val);
	t[p] = max(t[p * 2], t[p * 2 + 1]);
}
void update2(int p, int l, int r, int ql, int qr, int val) {
	if (ql <= l && r <= qr) {
		t2[p] = max(t2[p], val);
		lazy2[p] = max(lazy2[p], val);
		return;
	}
	push_down2(p);
	int mid = (l + r) / 2;
	if (ql <= mid) update2(p * 2, l, mid, ql, qr, val);
	if (qr > mid) update2(p * 2 + 1, mid + 1, r, ql, qr, val);
	t2[p] = max(t2[p * 2], t2[p * 2 + 1]);
}
int query(int p, int l, int r, int ql, int qr) {
	if (ql <= l && r <= qr) return t[p];
	push_down(p);
	int mid = (l + r) / 2;
	int res = -1e18;
	if (ql <= mid) res = max(res, query(p * 2, l, mid, ql, qr));
	if (qr > mid) res = max(res, query(p * 2 + 1, mid + 1, r, ql, qr));
	return res;
}
int query2(int p, int l, int r, int ql, int qr) {
	if (ql <= l && r <= qr) return t2[p];
	push_down2(p);
	int mid = (l + r) / 2;
	int res = -1e18;
	if (ql <= mid) res = max(res, query2(p * 2, l, mid, ql, qr));
	if (qr > mid) res = max(res, query2(p * 2 + 1, mid + 1, r, ql, qr));
	return res;
}
signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin >> n;
	for (int i = 1; i <= n; i++) {
		cin >> a[i];
		p[a[i]] = i;
		dp[i] = -1e18;
	}
	build(1, 1, n);
	stack<int> s;
	for (int i = n; i >= 1; i--) {
		while (!s.empty() && a[s.top()] <= a[i]) s.pop();
		f1[i] = (s.empty() ? n + 1 : s.top());
		s.push(i);
	}
	while (!s.empty()) s.pop();
	for (int i = 1; i <= n; i++) {
		while (!s.empty() && a[s.top()] <= a[i]) s.pop();
		f2[i] = (s.empty() ? 0 : s.top());
		s.push(i);
	}
	int ma = 0;
	for (int i = n; i >= 1; i--) {
		int pos = p[i];
		if (i == n) {
			dp[i] = 0;
		} else {
			if (1 <= pos - 1) {
				int l = query(1, 1, n, pos, pos);
				if (l != -1e18) {
					dp[i] = max(dp[i], l + pos);
				}
			}
			if (pos + 1 <= n) {
				int r = query2(1, 1, n, pos, pos);
				if (r != -1e18) {
					dp[i] = max(dp[i], r - pos);
				}
			}
		}
		if (dp[i] != -1e18) {
			if (pos + 1 <= f1[pos] - 1) {
				update(1, 1, n, pos + 1, f1[pos] - 1, dp[i] - pos);
			}
			if (f2[pos] + 1 <= pos - 1) {
				update2(1, 1, n, f2[pos] + 1, pos - 1, dp[i] + pos);
			}
		}
		ma = max(ma, dp[i]);
	}
	cout << ma;
	return 0;
}
```

---

### 题解 7：题解：AT_abc435_f [ABC435F] Cat exercise

- 作者：Wxb2010（UID 1415227）
- 发布时间：2025-12-07 08:37
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ut4zobe0

# 前言

前置知识：笛卡尔树，[模板题](https://www.luogu.com.cn/problem/P5854)。

# 分析

转化一下形式：

- 可以将当前点的所在区间删去一个前缀或一个后缀。

- 前往当前点所在区间的最大值点（除了当前点），并仅保留该侧区间。

- 最大化移动距离。

则利用第一点，我们可以通过完全删除左或右侧实现定向移动。

下面给出一个**最优性结论**：

设当前在 $i$ 处，则应有 $i$ 为当前区间最大值点，$j,k$ 在当前区间中且在 $i$ 的同侧，不妨设 $i<j,k$，再不妨设 $P_j<P_k$。

则从 $i$ 直接移动到 $j$ 一定不优于先移动到 $k$ 再移动到 $j$。

结论是容易证明的，$j-i\le k-i+|j-k|$。

设 $i$ 左侧**首个**大于 $P_i$ 的位置为 $L_i$，右侧为 $R_i$，记 $fa_i$ 为 $L_i,R_i$ 中，$P$ 较小者。

注：要求是**首个**是因为有移向最大值点的限制与最优性结论。

则至少存在一种最优方案，满足任意一次移动都为：$fa_i$ 移向 $i$，证明可以应用最优性结论。

发现形式其实是一棵笛卡尔树，建出然后树上 dp 即可。

时空复杂度均为 $O(n)$。

# 实现

[赛时记录](https://atcoder.jp/contests/abc435/submissions/71498886)。

::::info[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define N 200005

int ls[N],rs[N],stk[N];
int A[N],rt,tp,n;//构建笛卡尔树
long long dp[N];

inline int read(){
    int a=0,ch=getchar();
    while(!isdigit(ch)) ch=getchar();
    while(isdigit(ch)) a=10*a+ch-'0',ch=getchar();
    return a;
}

void dfs(int u){//树上 dp，max 相当于抉择向哪一侧移动
    if(rs[u]){
        dfs(rs[u]),dp[u]=max(dp[u],rs[u]-u+dp[rs[u]]);
    }
    if(ls[u]){
        dfs(ls[u]),dp[u]=max(dp[u],u-ls[u]+dp[ls[u]]);
    }
}

int main(){
    n=read();
    for(int i=1;i<=n;i++){//建笛卡尔树
        A[i]=read();
        while(tp&&A[stk[tp]]<A[i]){
            rs[stk[tp]]=ls[i],ls[i]=stk[tp--]; 
        }   
        if(tp==0) rt=i;
        else rs[stk[tp]]=i;
        stk[++tp]=i;
    }
    dfs(rt),printf("%lld",dp[rt]);
    return 0;
}
```
::::

---

### 题解 8：ABC435F

- 作者：N1tr0us_Acid（UID 780514）
- 发布时间：2025-12-06 22:06
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qnsodhxi

应该是目前最快通过的一次 F 了。


# $\texttt{Solution}$
有点难想，但是可以慢慢来。


假设猫在第 $i$ 个塔上，现在去掉第 $j$ 个塔。


1. 若 $i < j$，则猫不会动，且猫再也不能到达第 $j$ 个及后面的塔了。
2. 若 $i > j$，则猫不会动，且猫再也不能到达第 $j$ 个及前面的塔了。
3. 若 $i = j$，则猫会动，若猫跳到了左边某个塔，则其再也不能跳到第 $j$ 个及后面的塔了；若猫跳到了右边某个塔，则其再也不能跳到第 $j$ 个及前面的塔了。


欸你发现啊每次去掉一个塔，猫所能到达的塔的数量是严格不增且是**一段连续的区间**。所以你联想到把这个序列放到一棵树上。


这棵树应该这样建：假设当前猫能到达的区间为 $[l,r]$，猫在第 $i$ 个位置，设 $[l,i - 1]$ 的最大值的位置是 $ls$，$[i + 1, r]$ 的最大值的位置是 $rs$，那么如果猫往左边跳必然跳到 $ls$，向右必然跳到 $rs$，那么在树上，$ls$ 和 $rs$ 就是 $i$ 的两个儿子，边权就是距离。


如何找到 $ls$ 和 $rs$？我们选择 st 表预处理。


我们以样例为例：
![](https://cdn.luogu.com.cn/upload/image_hosting/u0udof4c.png)
图中的节点编号即为序列的下标，旁边括号内的数字就是序列上对应的数，红色数字就是距离。


这样我们发现，每沿着一条边走，就相当于猫在序列上跳了一次，那么答案就是某一条链上的边权和，直接 dfs 找最大的边权和就行了。


# $\texttt{Code}$
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define endl '\n'
int n;
const int N = 2e5 + 10;
int a[N];
int f[N][25]; // st 表
int lg[N];
int pos[N];
int ans;
typedef pair <int, int> pii;
vector <pii> G[N];
int qmax(int l, int r) {
	int len = r - l + 1;
	len = lg[len];
	int k1 = f[l][len], k2 = f[r - (1ll << len) + 1][len];
	if(a[k1] > a[k2]) return k1;
	return k2;
}
int dfs(int l, int r) {
	if(l > r) return 0;
	if(l == r) return l;
	int now = qmax(l, r);
	int k1 = dfs(l, now - 1), k2 = dfs(now + 1, r);
	G[now].push_back({k1, abs(now - k1)});
	G[now].push_back({k2, abs(now - k2)});
	return now;
}
void dfs2(int now, int sum) {
	if(!G[now].size()) ans = max(ans, sum);
	else {
		for (auto [u, v] : G[now]) {
			if(!u) continue ;
			dfs2(u, sum + v);
		}
	}
}
signed main(void) {
    ios :: sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n;
    for (int i = 2; i <= n + 5; i ++) lg[i] = lg[i >> 1] + 1;
    for (int i = 1; i <= n; i ++) {
    	cin >> a[i];
    	pos[a[i]] = i;
    	f[i][0] = i;
    }
    for (int j = 1; j <= 24; j ++) {
    	for (int i = 1; i <= (n - (1ll << j) + 1); i ++) {
    		int k1 = f[i][j - 1], k2 = f[i + (1ll << (j - 1))][j - 1];
    		if(a[k1] > a[k2]) f[i][j] = k1;
    		else f[i][j] = k2;
    	}
    }
    dfs(1, n); // 区间分割连边
    dfs2(qmax(1, n), 0);
    cout << ans;
    return 0;
}
```


应该有更简洁的做法，但是我不会，没有写出来。

---

### 题解 9：题解：AT_abc435_f [ABC435F] Cat exercise

- 作者：Tomwsc（UID 1418967）
- 发布时间：2025-12-07 10:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/g92tnc74

第一次 A 到 F 呢！怎么那么水……

## 思路

贪心地考虑，设猫所在的位置为 $k$，则每次进行操作时，将 $k-1$ 或 $k$ 或 $k+1$ 移除肯定是最优的。

考虑一个朴素的 bfs 模拟。即每次都将猫所在的位置 ```push``` 进队，同时记录一个猫能到达的最远的左右边界 $l$、$r$，然后查找左右两边的最大值的位置。设猫此时在 $pos$，则下一步猫可以去到区间 $[l, pos-1]$ 或 $[pos+1,r]$，因此将这两个区间与区间内最大值的位置 ```push``` 进队即可。因为每一个位置只会被 ```push``` 进队一次，所以时间复杂度为 $O(n^2)$。

考虑优化，发现这是容易的，只需要加快最大值位置的查询即可。这个东西可以用线段树、$\operatorname{ST}$ 表快速实现， 此时时间复杂度为 $O(n\log n)$。

## 代码

记得开 ```long long```，不然会挂三个点。

::::success[AC Code]
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

using ll = long long;
using ld = long double;
using ull = unsigned long long;
using i128 = __int128;

using PII = pair<int, int>;
using PLL = pair<ll, ll>;

constexpr ll inf = (1ll << 62);
constexpr int N = 2e5 + 10;

int n;
vector<int> a(N);
struct Node {
	int maxn, pos;
} tree[N << 2];

void pushup(int p) {
	tree[p].maxn = max(tree[p << 1].maxn, tree[p << 1 | 1].maxn);
	if (tree[p << 1].maxn > tree[p << 1 | 1].maxn) tree[p].pos = tree[p << 1].pos;
	else tree[p].pos = tree[p << 1 | 1].pos;
}

void build(int l, int r, int p) {
	if (l == r) {
		tree[p].maxn = a[l];
		tree[p].pos = l;
		return;
	}
	int mid = l + r >> 1;
	build(l, mid, p << 1);
	build(mid + 1, r, p << 1 | 1);
	pushup(p);
}

Node query(int l, int r, int x, int y, int p) {
	if (x <= l && r <= y) {
		return tree[p];
	}
	int mid = l + r >> 1;
	if (y <= mid) return query(l, mid, x, y, p << 1);
	if (x > mid) return query(mid + 1, r, x, y, p << 1 | 1);
	Node ans1 = query(l, mid, x, y, p << 1);
	Node ans2 = query(mid + 1, r, x, y, p << 1 | 1);
	if (ans1.maxn > ans2.maxn) return {ans1.maxn, ans1.pos};
	else return {ans2.maxn, ans2.pos};
}

struct Info {
	Node x;
	int l, r, ans;
};

void solve() {
	cin >> n;
	for (int i = 0; i < n; i++) {
		cin >> a[i];
	}
	build(0, n - 1, 1);
	Node x = tree[1];
	queue<Info> q;
	q.push({x, 0, n - 1});
	int res = 0;
	while (!q.empty()) {
		auto [cur, l, r, ans] = q.front();
		auto [maxn, pos] = cur;
		res = max(res, ans);
		q.pop();
		Node maxn1 = {0, 0}, maxn2 = {0, 0};
		if (pos != l) maxn1 = query(0, n - 1, l, pos - 1, 1);
		if (pos != r) maxn2 = query(0, n - 1, pos + 1, r, 1);
		if (maxn1.maxn != 0) q.push({maxn1, l, pos - 1, ans + pos - maxn1.pos});
		if (maxn2.maxn != 0) q.push({maxn2, pos + 1, r, ans + maxn2.pos - pos});
	}
	cout << res << "\n";
}

signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int t = 1;
	// cin >> t;
	while (t--) {
		solve();
	}
	return 0;
}
```
::::

---

### 题解 10：题解：AT_abc435_f [ABC435F] Cat exercise

- 作者：xixisuper（UID 580107）
- 发布时间：2025-12-07 11:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7eapwi9c

简单题。

## 思路

分析一下，假设现在连通的部分是 $[L,R]$，猫现在在位置 $x$ 上，下一步决策应该是什么？

首先你如果把 $x$ 撤掉，那么就相当于把 $[L,R]$ 分成 $[L,x)$ 和 $(x,R]$ 两部分，你肯定需要选择往其中一部分跳，而因为你撤掉一个位置是没有代价的，所以你可以决定其向哪一边移动。

继续分析，猫能够跳到的地方一定是一些前缀最大值（如果往左跳就是后缀最大值）。这时你发现，如果我让猫**跳到最后一个前缀最大值位置（往左跳就是第一个后缀最大值位置）是一定不劣的。**

证明是简单的，因为往这里跳不仅刚才能跳的地方以后也能跳，还可以跳到一些刚才跳不到的地方。

而注意到，$(x,R]$ 的**最后一个前缀最大值位置**，就是 $(x,R]$ 的**最大值位置**。$[L,x)$ 的**第一个后缀最大值位置**，就是 $[L,x)$ 的**最大值位置**。找这个位置直接 st 表就好了。

所以你只要定义一个 `solve(l,r)`，每次从 `solve(l,x-1)` 和 `solve(x+1,r)` 决策一个价值更大的转移即可，注意边界。

归到时间复杂度分析，你发现每个位置仅会在一个区间中担任最大值，所以时间复杂度为 $O(n\log n)$。

[Submission.](https://atcoder.jp/contests/abc435/submissions/71502692)

后来才发现，实际上那个贪心策略就是在遍历笛卡尔树，所以能够做到 $O(n)$。

---

### 题解 11：题解：AT_abc435_f [ABC435F] Cat exercise

- 作者：WonderStone_（UID 1075130）
- 发布时间：2025-12-07 16:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jwkykhd2

### *[Cat Exercise](https://atcoder.jp/contests/abc435/tasks/abc435_f)*

## 题目大意
有 $N$ 个猫塔排成一行，每个塔的高度是一个 $1$ 到 $N$ 的排列。猫初始在最高的塔上（高度 $N$）。$\\$
Takahashi 会按照某种顺序依次移除塔。当移除猫所在的塔时，猫会移动到当前连通块中最高的塔（除了被移除的塔）。猫的移动距离是两塔之间的下标差的绝对值。$\\$
目标：最大化猫的总移动距离。

## 题目详解
注意到以下几个性质：
1. **连通块的最高塔**：每次移除猫所在的塔时，猫会移动到当前连通块中最高的塔。这个塔在原始序列中是当前连通块中高度最大的塔。
2. **决策点**：当猫在某个塔上时，我们可以选择先移除哪个子树（左或右）的塔，从而控制猫的移动方向。

然后我们就会发现~~前几天才看过笛卡尔树资料的我赚翻了~~问题可以**转化为在[笛卡尔树](https://oi-wiki.org/ds/cartesian-tree/)上的动态规划问题**。

首先是构建笛卡尔树：
* 中序遍历得到原始序列顺序（下标顺序）
* 每个节点的值（高度）大于其子节点的值

具体构造方法可以**用单调栈**模板实现，详情可参考链接。

接下来就是**动态规划**：$\\$
定义 $dp_u$：猫当前在节点 $u$（塔）时，**从此刻到结束所能获得的最大总移动距离**。

状态转移也很容易想明白：
$$
dp_u=\max 
\begin{cases}
  |idx_u-idx_l|+dp_l\\
  |idx_u-idx_r|+dp_r\\
\end{cases}
$$

其中其中 $l$ 和 $r$ 分别是 $u$ 的左右子节点，$idx_i$ 表示指节点 $i$ 在原数组中的下标（位置）。

解释：
- 当猫在节点 $u$ 时，我们可以通过移除顺序控制猫在 $u$ 被移除时移动到左子节点或右子节点
- 移动到左子节点后，问题转化为从 $l$ 开始的子问题（加上移动距离）
- 移动到右子节点同理
- 我们选择能获得更大总距离的移动方向

## 代码详解
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
stack<int> st,stk1,stk2;
int n,rot,p[400005],lch[400005],rch[400005],dp[400005];
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    cin>>n;
    for(int i=1;i<=n;i++) cin>>p[i];
    //构建笛卡尔树
    for(int i=1;i<=n;i++){
        int lst=0;
        //维护单调递减栈
        while(!st.empty()&&p[st.top()]<p[i]){
            lst=st.top();
            st.pop();
        }
        //当前节点连接弹出的最后一个节点作为左子节点
        if(lst) lch[i]=lst;
        //栈顶节点连接当前节点作为右子节点
        if(!st.empty()) rch[st.top()]=i;
        st.push(i);
    }
    //获取根节点（栈底元素）
    while(st.size()>1) st.pop();
    rot=st.top();
    //后序遍历计算dp值
    stk1.push(rot);
    //先序遍历顺序压入stk2，实现后序遍历
    while(!stk1.empty()){
        int u=stk1.top();
        stk1.pop();
        stk2.push(u);
        if(lch[u]) stk1.push(lch[u]);
        if(rch[u]) stk1.push(rch[u]);
    }
    //后序遍历计算dp
    while(!stk2.empty()){
        int u=stk2.top();
        stk2.pop();
        //转移公式同上描述
        int dl=0,dr=0;
        if(lch[u]) dl=abs(u-lch[u])+dp[lch[u]];
        if(rch[u]) dr=abs(u-rch[u])+dp[rch[u]];
        dp[u]=max(dl,dr);
    }
    cout<<dp[rot];
    return 0;
}
```

### 温馨提示
不开 `long long` 见祖宗。

---

### 题解 12：abc435f

- 作者：Liyunze123（UID 816821）
- 发布时间：2025-12-07 09:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3b6nuy3q

思路是显然的。考虑 $f(i,l,r)$ 为猫在 $i$，可以到达区间为 $[l,r]$ 的最大步数（$i$ 为区间内最大值的下标）。

令 $get(l,r)$ 为区间 $[l,r]$ 中最大值的下标，用 st 表维护。

显然有 $f(i,l,r)=\max(f(get(l,i-1),l,i-1)+i-get(l,i-1),f(get(i+1,r),i+1,r)+get(i+1,r)-i)$。递归去做即可。

放一个[代码链接](https://atcoder.jp/contests/abc435/submissions/71495271)

---

### 题解 13：题解：AT_abc435_f [ABC435F] Cat exercise

- 作者：Imerance1018（UID 1016560）
- 发布时间：2025-12-07 15:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qm6mi35h

发现每次操作与当前位置 $x$ 连通的都是一段区间 $[l,r]$，且 $x$ 作为 $[l,r]$ 最大值位置可以 st 表求出。特判 $x$ 为区间端点的情况。

可以通过拿走 $x-1$ 或 $x+1$ 位置的数来强制令猫往左边/右边跑，且跑了左边就不能跑右边。移走其他位置显然不会使答案更优。递归当前区间 $[l,r]$ 求解答案，每次对左右两个区间结果取最大值即可。

[代码。](https://atcoder.jp/contests/abc435/submissions/71498379)

---

### 题解 14：题解：AT_abc435_f [ABC435F] Cat exercise

- 作者：Exscallop64_（UID 732034）
- 发布时间：2025-12-07 14:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/heip0ds3

## 题目简述

有 $n$ 个塔，$p_i$ 表示第 $i$ 个塔的高度，保证 $p$ 为 $1 \sim n$ 的排列。一开始猫在高度为 $n$ 的塔上。

你需要依次拆塔，每一次拆塔前：

+ 若所拆塔并非猫此时所在的塔，则猫不动。
+ 否则，猫会跳到可以通过从当前塔不断跳相邻且未拆除的塔所能到达的塔中高度最大的（除当前塔）。若没有塔可以跳，则结束。

猫从塔 $i$ 移动到 $j$ 所需移动的距离为 $\vert i - j \vert$，求最后猫移动距离之和的最大值。

## 思路

糖题，提供一种 DP 做法。

令 $l_i$ 为塔 $i$ 左边第一个高度比 $i$ 高的塔，$r_i$ 为塔 $i$ 右边第一个高度比 $i$ 高的塔。

则有一个结论：猫要想跳到 $i$，则它上一个所在的塔只可能为 $l_i$ 或 $r_i$。

考虑反证法：存在 $j$（$j > i,j \neq r_i$），猫从 $j$ 跳到了 $i$，证明这样是不可能的，首先要想从 $j$ 跳到 $i$ 则 $[i,j]$ 之间的塔一定没拆，分两种情况讨论。

+ $p_j < p_{r_i}$，则令 $j'$ 为 $j$ 上一次猫所在的塔，因为 $[i,j]$ 之间的塔一定没拆且 $r_i$ 比 $j$ 高，所以猫在 $j'$ 时会直接跳到 $r_i$，而非 $j$，与 $j$ 的定义矛盾。
+ $p_j > p_{r_i} > p_i$，因为 $j$ 既可以到 $i$ 也可以到 $r_i$，而因为 $p_{r_i} > i$，则猫下一步一定不会跳到 $i$，与命题矛盾。

$j$ 在 $i$ 左边且不等于 $l_i$ 时是类似的。

综上，我们不妨对于每个 $i$ 建立两条边： $l_i \to i$ 和 $r_i \to i$，则显然建出来的图为 DAG。

令 $u \to v$ 的边权为 $\vert u - v \vert$，所以就是最长路板子了。

## 复杂度分析

+ 时间复杂度：$l_i,r_i$ 单调栈处理，拓扑排序 DP $O(n)$，总复杂度 $O(n)$。
+ 空间复杂度：至多 $2n$ 条边，$O(n)$。

```cpp
#include<bits/stdc++.h>

using namespace std;

using ll = long long;

const int MAXN = 2e5 + 5;
const ll INF = 1e18;

int n, p[MAXN], tot, stk[MAXN], ind[MAXN];
ll dp[MAXN];
vector<int> G[MAXN];

int main(){
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> n;
  for(int i = 1; i <= n; i++){
    cin >> p[i];
  }
  tot = 0;
  for(int i = 1; i <= n; i++){
    for(; tot && p[stk[tot]] < p[i]; G[i].push_back(stk[tot]), ind[stk[tot]]++, tot--);
    stk[++tot] = i;
  }
  tot = 0;
  for(int i = n; i >= 0; i--){
    for(; tot && p[stk[tot]] < p[i]; G[i].push_back(stk[tot]), ind[stk[tot]]++, tot--);
    stk[++tot] = i;
  }
  queue<int> que;
  for(int i = 1; i <= n; i++){
    dp[i] = p[i] == n ? 0 : -INF;
    if(!ind[i]) que.push(i);
  }
  for(; !que.empty(); ){
    int u = que.front(); que.pop();
    for(int v : G[u]){
      dp[v] = max(dp[v], dp[u] + abs(u - v));
      if(!--ind[v]) que.push(v);
    }
  }
  cout << *max_element(dp + 1, dp + 1 + n);
  return 0;
}
``````

---

### 题解 15：题解：AT_abc435_f [ABC435F] Cat exercise

- 作者：anke2017（UID 1076971）
- 发布时间：2025-12-07 14:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yq2nlt9a

赛时差点 $\color{yellow}2000+$ pef 了，呜呜呜。

考虑到我们在一个点不可能跳到比这个点大的值（如果存在这种情况，则这两个点之间是联通的，那就不可能跳到这个点上，而应该到那个点上），而且要么往左跳（然后不再返回右侧），要么往右跳（然后也不再返回左侧），我们可以建立笛卡尔树。

然后我们发现，猫的路径其实是从笛卡尔树的根上开始，然后不断往儿子跳，直到到达叶子节点为止。而且我们可以选择每一次如何跳（通过把另一边的点先全部摧毁再摧毁当前节点的方式）。树形 dp 即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int l[201010];
int r[201010];
int p[202010];
int dp[202010];
int dfs(int now)
{
	if(!now)return 0;
	return dp[now]=max(l[now]?dfs(l[now])+now-l[now]:0ll,r[now]?dfs(r[now])+r[now]-now:0ll);
}
signed main()
{
	ios::sync_with_stdio(false);cin.tie(0);
	int n;cin>>n;
	for(int i=1;i<=n;i++)cin>>p[i];
	stack<int> st;st.push(1);
	for(int i=2;i<=n;i++)
	{
		while(st.size()&&p[st.top()]<p[i])
		{
			int t=st.top();st.pop();
			l[i]=t;
		}
		if(st.size())r[st.top()]=i;
		st.push(i);
	}
//上面是在建立笛卡尔树
	int now=0;
	for(int i=1;i<=n;i++)
		if(p[i]==n)now=i;
	cout<<dfs(now)<<'\n';
	return 0;
}
```

---

### 题解 16：题解：AT_abc435_f [ABC435F] Cat exercise

- 作者：Muyangmiku（UID 933074）
- 发布时间：2025-12-07 10:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/di4hdtgt

F 题最简单的一集。

如果我们要删掉一座塔，左右区间就分隔了，另一边怎么操作都不会影响，因此我们可以贪心选择跳后续收益更高的那边，直接分治 DFS 就好了。

需要区间最大值，这里使用 ST 表维护（可以线段树，这一场好多题都可线段树）。

关于时间复杂度，每个塔最多作为区间最大值一次，然后就被删掉了，所以 DFS 是 $O(n)$ 的，加上 ST 表预处理就是 $O(n\log n)$。
### Code
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll=long long;
const int N=2e5+5;
int n,a[N],st[N][30];
int mx(int x,int y){
    return (a[x]>a[y]?x:y);
}
void init(){
	for(int i=1;i<=n;i++) st[i][0]=i;
	for(int len=1;(1<<len)<=n;len++)
		for(int l=1;l+(1<<len)-1<=n;l++)
			st[l][len]=mx(st[l][len-1],st[l+(1<<len-1)][len-1]);
}
int query(int l,int r){
	int k=log(r-l+1)/log(2.0);
	return mx(st[l][k],st[r-(1<<k)+1][k]);
}
ll dfs(int l,int r){
    if(l>r) return 0;
    int m=query(l,r);
    ll res=0;
    if(l<m) res=max(res,abs(m-query(l,m-1))+dfs(l,m-1));
    if(m<r) res=max(res,abs(m-query(m+1,r))+dfs(m+1,r));
    return res;
}
int main(){
    ios::sync_with_stdio(0);cin.tie(0);
    cin>>n;
    for(int i=1;i<=n;i++) cin>>a[i];
    init();
    cout<<dfs(1,n);
    return 0;
}
/*g++ -O2 -std=c++17 test.cpp -o test && .\test< in.txt > out.txt*/
```

---

### 题解 17：[ABC435F] Cat Exercise 题解

- 作者：tcqwq（UID 532560）
- 发布时间：2025-12-06 22:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6pf6qbnw

区间最大值分治。

不难发现小猫一直会位于一个区间的最高的塔上。考虑对此分治。

设 $F(l,r)$ 表示，小猫只能在 $[l,r]$ 内活动，现在在 $[l,r]$ 最高的塔上，还能运动的距离。

考虑找到 $F(l,r)$ 的最高的塔是哪一座，记为 $pos$。

从 $pos$ 位置把 $[l,r]$ 劈成两半。显然我们一定会把 $pos$ 这座塔拆掉。

如果我们钦定 $pos-1$ 和 $pos+1$ 中拆掉一个，那么小猫一定会去到另一侧。

事实上，我们只用在这两个决策中取 $\max$ 即可：

- 拆掉 $pos+1$ 和 $pos$，小猫会移动到 $[l,pos-1]$ 的最高的塔 $mx$ 上。  
  此时移动的距离为 $F(l,pos-1)+|mx-pos|$。

- 拆掉 $pos-1$ 和 $pos$，小猫会移动到 $[pos+1,r]$ 的最高的塔 $mx$ 上。  
  此时移动的距离为 $F(pos+1,r)+|mx-pos|$。

证明如下：

> 以 $[l,pos-1]$ 为例。
> 
> 假设我们要求小猫接下来要去的塔为 $t$，且 $t \neq mx$。
> - 如果 $t < mx < pos$，则小猫一定会去 $mx$ 而不去 $t$。
> - 如果 $mx < t < pos$，考虑在 $[l,pos-1]$ 做出从 $mx$ 到 $t$ 的决策。显然不劣。

考虑算出 $F(l,r)$ 一共被调用多少次。

想象成区间合并的过程，初始有 $n$ 个区间 $[1,1],[2,2],\dots,[n,n]$，然后每次把两个区间合并。

合并至多 $n-1$ 次，所以 $F(l,r)$ 至多调用 $2n-1$ 次。

使用 ST 表之类的数据结构，维护静态区间最大值位置，即可做到 $O(n \log n)$。

[Submission](https://atcoder.jp/contests/abc435/submissions/71495165)

感谢 AtCoder 送我了个 43:08(+2) 做完 A ~ F。

---

### 题解 18：题解：AT_abc435_f [ABC435F] Cat exercise

- 作者：Him_shu（UID 905885）
- 发布时间：2025-12-07 09:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0bomal1o

**题目传送门**：[AT_abc435_f](https://atcoder.jp/contests/abc435/tasks/abc435_f)

----

## 题目

有 $N$ 个塔排成一行，第 $i$ 个塔高度为 $P_i$，$P$ 是一个 $1$ 到 $N$ 的排列。猫初始在高度为 $N$ 的塔上。

高桥会依次移除塔，规则如下：
- 移除塔时，如果猫不在该塔上，猫不动
- 如果猫在该塔上，且该塔左右至少有一侧相邻的塔未被移除，则猫移动到**从该塔出发，只通过相邻未移除塔可达的所有塔中，高度最高**的塔，移动距离为两塔位置差
- 如果猫在该塔上且两侧都无相邻未移除塔，则结束

求**合理安排移除顺序**下，猫移动总距离的最大值。

## 分析

本题的关键是发现猫的移动路径与**笛卡尔树**的结构密切相关。

猫总是从当前塔移动到**可达区域中高度最大**的塔。

构建出笛卡尔树，猫会从当前节点跳到两个儿子（大儿子直接删当前节点，小儿子就先删大儿子和当前节点的一开始的点，后删当前节点）。

令两个点的边权为两个点的距离，那么问题就变成了给一颗有权树，求在所有点中到根节点距离的最大值。

这个非常好实现，看代码。


## Code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define File(x) (freopen(x".in","r",stdin),freopen(x".out","w",stdout))
#define Filein(x) (freopen(x".in","r",stdin))
#define int long long
#define ft first
#define sc second
const int N=2e5+5,inf=1e14,mod=1e9+7;
int n;
int a[N];
int sum[N];
int ans;
struct RMQ{
    pair<int,int> dp[N][22];
    void RMQ_init(int m,int a[N]){
        for(int i=1;i<=m;i++)
            dp[i][0]={a[i],i};
        for(int j=1;j<=30;j++)
            for(int i=1;i+(1<<j)-1<=m;i++)
                dp[i][j]=max(dp[i][j-1],dp[i+(1<<(j-1))][j-1]);
    }
    int Max(int l,int r){
        int lg=log(r-l+1)*1.0/log(2.0);
        return max(dp[l][lg],dp[r-(1<<lg)+1][lg]).sc;
    }
}st;

// 递归构建笛卡尔树并计算距离
void DKTree(int l,int r,int fa){
    if(r<l)return;
    int x=st.Max(l,r);        // 当前区间最大值位置
    sum[x]=sum[fa]+abs(fa-x); // 计算累计距离
    ans=max(ans,sum[x]);      // 更新答案
    DKTree(l,x-1,x);          // 递归左子树
    DKTree(x+1,r,x);          // 递归右子树
}

void clear(){}

signed main(){
    cin>>n;
    for(int i=1;i<=n;i++)
        cin>>a[i];
    st.RMQ_init(n,a);
    // 以高度N的位置为根开始遍历
    DKTree(1,n,st.Max(1,n));
    cout<<ans;
    return 0;
}
```

---

### 题解 19：题解：AT_abc435_f [ABC435F] Cat exercise

- 作者：SClan_Official（UID 911054）
- 发布时间：2025-12-07 10:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/16il3aau

感觉黄吧。这个做法的思维难度大概就黄，ST 表也是黄，两个加起来最多就绿吧。

感觉上，每次不移除猫猫所在的地方是没用的……实则不然。

比如样例 $1$。第一次移除 $5$，第二次移除 $4$，然后猫猫就在 $3$ 的位置。动不了了！只能开始和 Takahashi 打架。

容易发现一个性质：任何时刻猫猫能到的地方都是一个区间。

实际上，每次移除猫猫所在的地方后，猫猫可能向左边走，也可能向右边走。向哪边走就看哪边更高。但是！Takahashi 可以移除掉高的一边的所有地方，让猫猫只能往另一边走。移除是没有代价的。也就是，Takahashi 可以自由地控制猫猫往那边走！

另一件事情是，如果一种情况下猫猫可以到达的区间是另一种情况的子区间，那么前者必然不比后者更优。因为可以通过把后者转化为前者并不带来任何代价。

所以，如果 Takahashi 想要猫猫往一边走，则他最好不要移除那一边的任何元素，已经移除掉的除外。

这样，猫猫往一边走之后所在的位置就是确定的。假设原本猫猫可以到达 $[l,r]$，现在猫猫在 $p$ 的位置，则 Takahashi 移除 $p$ 之后，如果他让猫猫往左走则猫猫会走到 $[l,p-1]$ 的最大的数字上，否则是 $[p+1,r]$ 的最大的数字上。

而如果左边或右边是空的，那么猫猫只能往一边走。

分治下去即可。不过暴力算单次是线性的，而这里有 $\mathcal O(n)$ 次，并且可能分割不均匀（比如单调的序列），所以需要用支持区间查询最大值的位置的数据结构优化，比如 ST 表。

使用 ST 表就可以做到预处理 $\mathcal O(n\log n)$，单层递归 $\Theta(1)$，总时间复杂度 $\mathcal O(n\log n)$。

注意需要开 `long long`，因为可以让猫猫在最左边和最右边反复横跳，比如形如 `n (n-2) (n-4) (n-6) ... 2 1 3 5 7 ... (n-7) (n-5) (n-3) (n-1)` 的数据（假设 $n$ 是偶数）。

::::info[代码&提交记录]

:::warning{open}
代码的注释中我没有认真分析。ST 表的单次查询实际上是 $\Theta(1)$ 的，只要你给 $\left\lfloor\log_2 x\right\rfloor$ 打个表。不过不影响总时间复杂度。
:::

[submission](https://atcoder.jp/contests/abc435/submissions/71500612)。

```cpp
/*
分析问题性质

原本可爱的猫猫想要往一边跑

但是你可以 block 那一边的最靠近猫猫所在的地方的元素

然后猫猫就只能往另一边跑了

那么你处理一个区间 max

然后分治下去

一共 O(n) 轮

每轮 O(log n) 复杂度

能过
*/
#include <cstdio>
#include <algorithm>

using namespace std;

int st[200005][25], smx[200005][25];
int a[200005];
int lg2[200005];

static pair<int, int> gtmax(int x, int y)
{
	int bsz = y - x + 1, lgbsz = lg2[bsz], vbsz = 1 << lgbsz;
	int res = max(st[x + vbsz - 1][lgbsz], st[y][lgbsz]);
	if (res == st[x + vbsz - 1][lgbsz]) return { res, smx[x + vbsz - 1][lgbsz] };
	else return { res, smx[y][lgbsz] };
}

long long solve(int l, int r)
{
	if (l == r) return 0; // 猫猫可爱！The cat jumps into Takahashi's arms!
	int pos = gtmax(l, r).second;
	if (pos == l) return solve(l + 1, r) + abs(gtmax(l + 1, r).second - l);
	if (pos == r) return solve(l, r - 1) + abs(r - gtmax(l, r - 1).second);
	int lp = gtmax(l, pos - 1).second, rp = gtmax(pos + 1, r).second;
	return max(abs(pos - lp) + solve(l, pos - 1), abs(rp - pos) + solve(pos + 1, r));
}

int main()
{
	int n;
	scanf("%d", &n);
	for (int i = 2; i <= n; i++)
	{
		lg2[i] = lg2[i / 2] + 1;
	}
	for (int i = 1; i <= n; i++)
	{
		scanf("%d", a + i);
		st[i][0] = a[i];
		smx[i][0] = i;
		for (int j = 1; (1 << j) <= i; j++)
		{
			st[i][j] = max(st[i][j - 1], st[i - (1 << (j - 1))][j - 1]);
			if (st[i][j] == st[i][j - 1]) smx[i][j] = smx[i][j - 1];
			else smx[i][j] = smx[i - (1 << (j - 1))][j - 1];
		}
	}
	printf("%lld\n", solve(1, n));
	return 0;
}
```

::::

---

