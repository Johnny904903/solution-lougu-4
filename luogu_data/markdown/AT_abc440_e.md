# AT_abc440_e [ABC440E] Cookies

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心, 堆, 排序, 优先队列
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc440_e

## 题目描述

有 $ N $ 种饼干，每种饼干有 $ 10^{100} $ 个。第 $ i $ 种饼干每块的美味度为 $ A_i $。

你需要从这些饼干中总共选择 $ K $ 块饼干。只有当所选饼干类型的多重集完全匹配时，两种选择方式才被认为是相同的。

对于每种可能的 $ \binom{N+K-1}{K} $ 种选择方式，考虑所选饼干的美味度总和。令 $ S_1,S_2,\dots $ 为这些总和按降序排列的结果（包括重复值）。请找出 $ S_1,\dots,S_X $。

## 输入格式

输入通过标准输入按以下格式给出：

> $ N $   $ K $   $ X $   
> $ A_1 $   $ \dots $   $ A_N $

## 输出格式

令 $ S_1,S_2,\dots $ 为选择 $ K $ 块饼干可能的美味度总和，按降序排列（包括重复值）。按此顺序输出 $ S_1,\dots,S_X $，每个值占一行。

## 样例

### 样例输入 #1

```text
2 4 3
20 10
```

### 样例输出 #1

```text
80
70
60
```

### 样例输入 #2

```text
3 100000 5
-1 -1 -1
```

### 样例输出 #2

```text
-100000
-100000
-100000
-100000
-100000
```

### 样例输入 #3

```text
9 14142 13
31 41 59 26 53 58 97 93 23
```

### 样例输出 #3

```text
1371774
1371770
1371766
1371762
1371758
1371754
1371750
1371746
1371742
1371738
1371736
1371735
1371734
```

## 提示

### 样例解释 #1

选择 $ 4 $ 块饼干有 $ 5 $ 种方式："从第 $ 1 $ 种选 $ k $ 块，从第 $ 2 $ 种选 $ 4-k $ 块"（$ 0\leq k \leq 4 $），所选饼干的美味度总和分别为 $ 80,70,60,50,40 $。

### 样例解释 #2

不同的饼干选择方式可能产生相同的美味度总和。

### 数据范围

- $ 1\leq N \leq 50 $；
- $ 1 \leq K \leq 10^5 $；
- $ 1 \leq X \leq \min\left(10^5, \binom{N+K-1}{K}\right) $；
- $ -10^9 \leq A_i \leq 10^9 $；
- 所有输入值均为整数。

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：题解：AT_abc440_e [ABC440E] Cookies

- 作者：nbhs23a28（UID 1271868）
- 发布时间：2026-01-13 21:33
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/5acsdzx0

求 $k$ 优解入门题，$n$ 为什么不开满到 $10^5$ 卡掉暴力？差评。

对于 $k$ 优解问题，显然地，我们可以建立一棵搜索树，每个节点维护一种调整状态，第 $i$ 层表示更改的第 $i$ 个数。很明显这是不可能开满的，于是我们维护状态一步步扩展中的节点即可。很明显新扩展是取最大价值，故开一个 ```priority_queue``` 维护即可（顺带维护调整个数、目前调整到哪了）。暴力做的想法是，对于已存在节点状态，暴力把下一个调整（如果未超过第 $k$ 层）的 $n$ 种加入优先队列中。还要考虑一个小问题，由于本题 cookie 无序，故为了防止重复，我们不妨钦定其摆放位置单调不减即可。由于本题 $n$ 只有 $50$，故此做法优先队列里有不超过 $nx$ 个数故能过。

但我们现在考虑 $n$ 开到 $10^5$ 怎么做。考虑对如上暴力过程如何剪枝，我们发现加入 $n$ 种造成了大量冗余入队，显然是可以优化的。具体而言，我们重构搜索树，采用“左孩子右兄弟”的方法，每次只加入最左儿子、最近的右侧兄弟，这个显然是仍然能保证最优性，这种做法能使队列里的数仅有不到 $2x$ 个。

好了现在你已经会了 $k$ 优解问题，快来挑战 P2048 超级钢琴。

---

### 题解 2：题解：AT_abc440_e [ABC440E] Cookies

- 作者：N1tr0us_Acid（UID 780514）
- 发布时间：2026-01-13 19:59
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/8uua3l0j

先排序。去重。


发现最大值就是全选最大的饼干。然后思考将最大的饼干替换成较小的，那么很好想的是换成次大饼干。显然把当前的一块换成后面的任何的饼干损失都不如换成下一块。


把问题普通化。假设我现在选了若干个第 $i$ 块，那么有两种选择，把第 $i-1$ 种饼干的其中一个换成第 $i$ 种，或把第 $i$ 种的一块换成第 $i+1$ 种。显然换多了肯定总和不优，每次换一个即可。然后把这两种情况扔进堆，每次取出堆顶输出并操作即可。


注意要统计上一种饼干和这一种饼干选了几个，如果这一种已经选的数量超过了上一种的数量，那么转移不合法。如果没有这一种饼干，就不能换成下一种。记录差值每次加上就可以实现方案的转移。


```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define endl '\n'
int n, k, x;
const int N = 55;
int a[N], cha[N];
struct node {
    int now, las, cnt, lim;
    bool operator < (const node &W) const {
        return now < W.now;
    }
};
priority_queue <node, vector <node>, less <node> > q;
signed main(void) {
    ios :: sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n >> k >> x;
    for (int i = 1; i <= n; i ++) cin >> a[i];
    sort(a + 1, a + n + 1);
    reverse(a + 1, a + n + 1);
    int flag = 0;
    for (int i = 1; i < n; i ++) cha[i] = a[i] - a[i + 1];
    flag = accumulate(cha + 1, cha + n, 0ll);
    if(!flag) {
        for (int i = 1; i <= x; i ++) cout << k * a[1] << endl;
        return 0;
    }
    cout << k * a[1] << endl;
    x --;
    if(x) {
        int pos = 1, summ = k * a[1];
        while (pos < n && cha[pos] == 0) pos ++;
        if(pos < n) q.push({summ - cha[pos], pos, 1, k});
        while (x && q.size()) {
            auto u = q.top();
            q.pop();
            cout << u.now << endl;
            if(u.cnt + 1 <= u.lim) q.push({u.now - cha[u.las], u.las, u.cnt + 1, u.lim}); // 只有当前种的数量小于刚转移过来时的上一种选的数量时才可以转换。
            int nxt = u.las + 1;
            while (nxt < n && cha[nxt] == 0) nxt ++;
            if(nxt < n) q.push({u.now - cha[nxt], nxt, 1, u.cnt}); // 把 u.cnt 塞进去，表示下一种饼干最多只能转换这么多。
            x --;
        }
    }
    return 0;
}
```

---

### 题解 3：题解：AT_abc440_e [ABC440E] Cookies

- 作者：dongzirui0817（UID 905593）
- 发布时间：2026-01-13 21:09
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/96bwpz58

看着像 dp，但做不了一点，故考虑类似最短路的玩意。

:::info[思路]{open}
首先要先列最短路状态，第一大的肯定是 $K\cdot \max A$。

那先给 $A_i$ 排序，然后考虑把最大的数的一部分换成其他数，使答案变小。那肯定要记转了几个为其他数。

然后你发现，选数的方式为 $i\to j\to k$ 和 $i\to k\to j$ 是一样的，被算了两遍。所以再记个上次转成哪个 $A_i$，下一次转移不超过它就可以了。
:::

具体做法如下。

1. 给 $A$ 从小到大排序。
2. 我们设一个集合 $S$，里边放一堆集合 $k=\{a,b,c\}$，其中 $a$ 表示现在的美味值，$b$ 为还有多少个曲奇可以从最大美味值调小，$c$ 表示上一次转成的 $A_i$ 下标。
3. 把 $\{A_N\cdot K,K,N-1\}$ 丢到 $S$ 中。
4. 每次从 $S$ 中取一个第一比较级（美味值）最大的集合 $k=\{a,b,c\}$，输出 $a$。
5. 如果 $b>0$，枚举 $i\in[1,c]$，然后把 $\{a-A_n+A_i,b-1,i\}$ 扔到 $S$ 里。
6. 如果输出次数未达到 $X$，回到第四步，反之结束。

做完了。使用该方法，您可以在 $1700$ ms 左右秒过。

:::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int n, k, x;
ll a[60];
vector <ll> ans;
multiset <array <ll, 3>> s;

int main() {
	cin >> n >> k >> x;
	for (int i = 1 ; i <= n ; i++) cin >> a[i];
	sort(a + 1, a + n + 1);
	s.insert({a[n] * k, n - 1, k});
	while (ans.size() < x) {
		auto w = *s.rbegin();
		s.erase(s.find(w));
		ans.push_back(w[0]);
		if (w[2]) {
			for (int i = 1 ; i <= w[1] ; i++) {
				ll v = w[0] - a[n] + a[i];
				s.insert({v, i, w[2] - 1});
			}
		}
	}
	for (auto v : ans) cout << v << endl;
	return 0;
}
```
:::

---

### 题解 4：题解：AT_abc440_e [ABC440E] Cookies

- 作者：banglee（UID 681292）
- 发布时间：2026-01-13 13:20
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/04u01sc5

## AT_abc440_e [ABC440E] Cookies 题解
[题目传送门](https://www.luogu.com.cn/problem/AT_abc440_e)

## 思路

选 $K$ 个饼干，相当于求非负整数解 $(c_1, c_2, \dots, c_N)$，其中 $\sum c_i = K$，总美味度为 $\sum c_i A_i$。

要得到最大和，所以尽可能多选美味度高的饼干。因此，先将 $A$ 降序排序。

从当前最优选择开始，通过将一个高美味度饼干换成下一个较低美味度饼干来生成次优解即可。

## Code
```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
#define int long long
struct node {
	vector<int> cnt;
	int sum;
	bool operator < (const node& x) const {
		return sum<x.sum;
	}
};
int n,k,x,a[55];
priority_queue<node> pq;
map<vector<int>,bool> vis;
signed main() {
	ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
	cin>>n>>k>>x;
	for (int i=1;i<=n;i++)
		cin>>a[i];
	sort(a+1,a+1+n,greater<int>());
	vector<int> t(n+1,0);
	t[1]=k;
	pq.push({t,k*a[1]}),vis[t]=true;
	while (x--) {
		node cur=pq.top(); pq.pop();
		cout<<cur.sum<<'\n';
		for (int i=1;i<n;i++)
			if (cur.cnt[i]>0) {
				vector<int> ncnt=cur.cnt;
				ncnt[i]--,ncnt[i+1]++;
				if (!vis[ncnt]) vis[ncnt]=true,pq.push({ncnt,cur.sum-a[i]+a[i+1]});
			}
	}
	return 0;
}
```

---

### 题解 5：题解：AT_abc440_e [ABC440E] Cookies

- 作者：lzdll（UID 925129）
- 发布时间：2026-01-13 15:47
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/t670to5x

赛时一直在写优先队列 bfs，比赛结束前发现正确性和复杂度只能保一个，四题遗憾离场。

## 做法
首先我们把序列 $a$ 从大到小排序，然后最大的一定是 $k \times a_1$，次大的一定是把一个 $a_1$ 换成 $a_2$，即 $(k-1)\times a_1+a_2$。

然后我们考虑第三大的是什么，这个时候有两种可能，分别是 $(k-1)\times a_1+a_3$ 和 $(k-2)\times a_1+a_2+a_2$。

这个时候我设想了一个优先队列 bfs：记录用 $a_i,(i\neq 1)$ 替换 $a_1$ 的次数，和当前替换到了哪一个 $i$。然后发现状态太多了，开始分析复杂度，考虑替换次数上界和替换到的位置上界，一直卡在这里。


---
我们发现这样设计状态不够精准，无法做到去重，并且有些状态的排名已经必大于 $x$ 了，但还在算。

我们需要设计一个更好的状态：我们直接把每种元素选的个数存到状态里。然后每一次取当前最优的状态输出，然后扩展，对于所有 $i\in [2,n]$ 如果 $i-1$ 的个数不为 $0$，把一个 $a_{i-1}$ 变为 $a_i$。

首先，扩展的这些状态都是有用的，这个状态能扩展到的别的状态，一定劣于这里边最优的状态，也就是说所有状态都可以通过一步步扩展得到（当然需要去重）。通过一步一步扩展，我们可以找到想要的前 $x$ 大。

然后每一次扩展 $\mathcal O(n)$ 个状态。我们需要找到前 $x$ 大的，所以只需要扩展 $x$ 次。复杂度为 $\mathcal O(nx\log(nx))$。

## 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,k,x,a[55];
bool cmp(int A,int B) {
	return A>B;
}
priority_queue<pair<int,vector<int> > >q;
map<vector<int>,bool>vis;
int calc(vector<int>&vec){
	int res=0;
	for(int i=0;i<n;++i) res+=vec[i]*a[i];
	return res;
}
signed main() {
	std::ios::sync_with_stdio(0),cin.tie(0);
	cin>>n>>k>>x;
	for(int i=0; i<n; ++i) cin>>a[i];
	sort(a,a+n,cmp);
	vector<int>init;
	init.push_back(k);
	for(int i=1;i<n;++i) init.push_back(0);
	vis[init]=1;
	q.push({calc(init),init});
	while(x--){
		int sum=q.top().first;
		vector<int>vec=q.top().second;
		q.pop();
		cout<<sum<<"\n";
		for(int i=1;i<n;++i){
			if(vec[i-1]){
				--vec[i-1],++vec[i];
				if(!vis[vec]) vis[vec]=1,q.push({calc(vec),vec});
				++vec[i-1],--vec[i];
			}
		}
	}
	return 0;
}
```

---

### 题解 6：AT_abc440_e

- 作者：Modest_xi（UID 717476）
- 发布时间：2026-01-12 19:55
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/gp80pa4m

## 做法
首先对它进行排序，选择最大的 $K$ 次显然为第一个输出的数。然后考虑进行逐次劣化当前局面，可能是将任意一个已选的数换成另一个较小的数。

而我们令每次劣化只将当前局面选择最小的数对它考虑劣化，而更大的数选择不变。如果最小的数分配相同，但最大的数分配不同，他们一定是在之前劣化最大的数的时候就产生了分歧。

而这样的劣化就一定保证不会出现重复的情况，因为之前的大数分配不会再次执行。所以不会超时。

## 代码
::::success[accepted]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,k,x,a[55];
bool cmp(int x,int y){
	return x>y;
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>k>>x;
	for(int i=1;i<=n;i++)cin>>a[i];
	sort(a+1,a+n+1,cmp);
	int sum=0;
	for(int i=1;i<=k;i++)sum+=a[1];
	multiset<pair<int,vector<int> > >s;
	s.insert({sum,{k}});
	while(x--)
	{
		auto p=s.end();
		p--;
		int u=(*p).first;
		cout<<u<<"\n";
		vector<int>cnt=(*p).second;
		s.erase(p);
		if(cnt.size()<n)
		{
			vector<int>PP=cnt;
			PP.push_back(0);
			int i=cnt.size();
			for(int j=cnt[cnt.size()-1];j>0;j--)
			{
				PP[PP.size()-1]=j;
				PP[PP.size()-2]=cnt[cnt.size()-1]-j;
				s.insert({u-j*(a[i]-a[i+1]),PP});
			}
		}
	}
	return 0;
}

```
::::

---

### 题解 7：题解：AT_abc440_e [ABC440E] Cookies

- 作者：FrozenRose（UID 1425632）
- 发布时间：2026-01-13 17:52
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/velukhii

打完 D 之后写 E 假了，于是摆烂去刷手机，不小心把 E 正解想出来了，又不小心 AC 了，遂发题解。

## 思路

首先我想的是将 $N$ 个数从大到小排序然后令 $b_i = a_i - a_{i+1}$。将 $K$ 个 $1$ 放进堆里，每次弹出 $b_i$ 最小的 $i$，再把 $i+1$ 放进去即可，放个 $sum$ 统计一下和就行。

但是这个做法是假的。

刷手机时忽然看到了不同寻常的 $N$。

于是就想到了正解。（个人感觉有点奇葩）

构造一个结构体，记录方案和 $s$，上一次修改的位置 $lst$，每个饼干出现的次数 $sum$。并且由于需要用堆所以要重定义小于号。

于是我们把当前最大方案弹出，再把这个方案分别从 $lst$ 到 $n-1$ 的每一种饼干换成下一种饼干（每一次用一个新结构体，$lst$ 防止方案重复），最后插入堆中。

时间复杂度应该是 $O(NK \log (NK))$。代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define PII pair<int,int>
#define fi first
#define se second
const int N=2e5+10;
int a[N];
struct node
{
	int s,lst,sum[60];
	node(){memset(sum,0,sizeof(sum));};
	bool friend operator<(node n1,node n2){return n1.s<n2.s;}
};
priority_queue<node>q;
signed main()
{
    int n,k,w;cin>>n>>k>>w;
    for(int i=1;i<=n;i++)cin>>a[i];
    sort(a+1,a+n+1,[](int x,int y){return x>y;});
	node n1;n1.s=a[1]*k;n1.sum[1]=k;n1.lst=1;
	q.push(n1);
    while(w--)
    {
        cout<<q.top().s<<'\n';
        node n1=q.top();q.pop();
        for(int i=n1.lst;i<n;i++)if(n1.sum[i])
        {
			node n2=n1;n2.sum[i]--,n2.sum[i+1]++;
			n2.s+=a[i+1]-a[i];n2.lst=i;
			q.push(n2);
		}
    }
    return 0;
}
```

---

### 题解 8：关联板块：最优化 -> 类 Dijkstra 扩展 | k 优解

- 作者：GY程袁浩（UID 566363）
- 发布时间：2026-01-13 17:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/dgpd1a0s

::::success[这题目有[力气（点击听音乐）](https://music.163.com/#/mv?id=5343487)]

经典 ABC 考场策略开局先开 E，结果被这力气题创思了，做了大概一个小时没做出来心态爆炸了，结果看 F 发现秒了，但是过了之后没时间做接下来的题了。

![这题目有力气](https://cdn.luogu.com.cn/upload/image_hosting/cp09gpk1.png)

::::

我们考虑先构造出最大的和，再通过这个和构造更小的，设当前序列的最大值是 $maxn$，则最大的是 $maxn\times k$。对于后续方案，肯定是 $-maxn+a_{i}$ 来使得和更小或者不变。我们使用一个优先队列记录当前的一个状态，每次对于和最大的状态计入答案，因为不会有曲奇比它更大了，这其实是类 Dijkstra 的结论。然后去扩展它。

为了不能超过 $k$ 块曲奇被更换，我们还需要记录当前被更换的曲奇个数。然后由于不区分曲奇的顺序，所以还需记录当前考虑到了更换哪种曲奇，下次枚举更换曲奇的时候应该从那种曲奇开始（包括上次那种），并且永远不可以使用 $maxn$ 对应的曲奇更换。

因此状态是 $(sum,replace,cur)$。使用优先队列维护即可。

考虑我们总共扩展 $O(X)$ 次，每次扩展枚举接下来使用哪种曲奇替换消耗 $O(n)$ 的复杂度。总复杂度：$O(nX \log (nX))$。按照 $a_{i}$ 排序之后常数小的可怕，我甚至可以怀疑它是 $O(X\log X+n\log n)$ 的，但是我不会证，会证或者证伪可以评论我。当队列中超过 $X$ 个元素的时候弹出当前最小的元素可以做到 $O(nx \log X)$，不过这个得用 `set`，常数大的要命。

[通过代码](https://atcoder.jp/contests/abc440/submissions/72400796)。

---

### 题解 9：题解：AT_abc440_e [ABC440E] Cookies

- 作者：Song_stok_SZH（UID 1053210）
- 发布时间：2026-01-13 21:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/c97v7up0

最优选择是显然的。

考虑让它变劣，也就是不断用更劣的曲奇种类去逐个替换。

假作法一：

将最优曲奇逐个替换为次优曲奇，再将次优曲奇逐个替换为次次优曲奇。

观察样例 $3$ 可以发现我们可以将若干个最优曲奇替换成次次优曲奇，而这个结果可能比全替换为次优曲奇更优。

思考变劣的本质，是我们将一个曲奇替换成仅次于其的曲奇，形式化地，曲奇降序排序，有当前选择 $[ch_1,\dots,ch_n]$，选择 $[ch_1,\dots,ch_i-1,ch_{i+1}+1,\dots,ch_n]$ 一定比当前劣。

假作法二：

将选择序列看成一个状态，从当前最优选择（堆顶）出发，遍历选择序列，若 $c_i\gt 0$，则将 $[\dots,ch_i-1,ch_{i+1}+1,\dots]$ 加入堆，重复这个过程。

这个做法时间超限，因为我们会多次进入一个状态，而去重本身（set）就存在时间常数问题。

考虑去重，之所以会多次进入一个状态，是因为：

$$
\begin{aligned}
[ch_1,\dots,ch_n]=&[ch_1,\dots,ch_i-1,ch_{i+1}+1,\dots,ch_n]\\
=&[ch_1,\dots,ch_{i'}-1,ch_{i'+1}+1,\dots,ch_n]\\
=&\dots
\end{aligned}
$$

而 $i$ 无限制，考虑人为限制，钦定 $i$ 为最大的可能 $i$，即为当前状态只能由一个只改变 $i=\max_{ch_i>0}^{i}$ 项的状态**改变时**得到。

换言之，我们若想从一个状态拓展得到其他状态，就只改变 $i=\max_{ch_i>0}^{i}$ 项，在不断 $ch_i-1,ch_{i+1}+1$ **中**得到新状态，**也就是每次 $ch_i-1,ch_{i+1}+1$ 后记录一个新状态**，注意加粗字体，否则与假作法一无异。

这样我们就确保了每个状态都被考虑一次。

[code](https://atcoder.jp/contests/abc440/submissions/72433849)

---

### 题解 10：[ABC440E] Cookies

- 作者：EasonCyx（UID 684354）
- 发布时间：2026-01-10 21:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/urtelc6g

# 题解
[题目传送门](https://www.luogu.com.cn/problem/AT_abc440_e)
## 思路
先将数组从大到小排序，显然 $s_1=k \times a_1$。  
可以证明每一种状态一定可以通过最初的 $k$ 个 $a_1$ 得到。  
使用优先队列，每个状态中记录当前从 $k \times a_1$ 里被扣除的数 $sum$，从最初状态开始，改变的数的个数 $total$，以及上次改变的数的编号 $last$。  
转移时，只要 $total$ 不为 $k$，接下来改变的数就可以是 $last+1,\dots,n$，最终取 $sum$ 最小的前 $x$ 个数，输出时输出 $k \times a_1-sum$ 即可。
## AC Code
``` cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
inline int read()
{
	int x = 0,p = 1;
	char c = getchar();
	while(c > '9' || c < '0')	p = c == '-' ? -1 : 1,c = getchar();
	while(c >= '0' && c <= '9')	x = (x << 1) + (x << 3) + (c ^ 48),c = getchar();
	return p * x;
}
template<typename _Tp> inline void _write(_Tp x) { if(x > 9) _write(x / 10); putchar(x % 10 | 48); }
template<typename _Tp> inline void write(_Tp x) { if(x < 0) putchar('-'),x = -x; _write(x); }
template<typename _Tp> inline void writeln(_Tp x) { write(x); puts(""); }
struct node { int sum,total,last; };
bool operator < (node x,node y) { return x.sum > y.sum; }
int a[60],d[60];
signed main()
{
    int n = read(),k = read(),x = read();
    for(int i = 1;i <= n;i++)	a[i] = read();
    sort(a + 1,a + n + 1,greater<int>());
    if(n == 1)
	{
        for(int i = 1;i <= x;i++)	writeln(k * a[1]);
        return 0;
    }
    for(int i = 1;i <= n - 1;i++)	d[i] = a[1] - a[i + 1];
    priority_queue<node> pq; pq.push({0,0,0});
    vector<int> v; v.reserve(x);
    while(v.size() < x) 
	{
        node cur = pq.top(); pq.pop();
        v.push_back(cur.sum);
        if(cur.total < k)
		{
            if(cur.last >= 1)	pq.push({cur.sum + d[cur.last],cur.total + 1,cur.last});
            for(int j = cur.last + 1;j <= n - 1;j++)
                pq.push({cur.sum + d[j],cur.total + 1,j});
        }
    }
    int base = k * a[1];
    for(int i = 0;i < v.size();i++)	writeln(base - v[i]);
    return 0;
}
```
[Atcoder提交记录](https://atcoder.jp/contests/abc440/submissions/72370220)

---

