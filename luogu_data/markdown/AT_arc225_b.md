# AT_arc225_b [ARC225B] Independent Nim

- 难度：提高+/省选−（difficulty=4）
- 标签：博弈论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc225_b

## 题目描述

给定一个长度为 $N$ 的整数序列 $A$。$A$ 的每个元素都是 $0$ 或 $1$。

Alice 和 Bob 进行一个游戏。Alice 先手，随后两人轮流进行如下操作：

- 选择一个或多个 $A$ 中的值为 $1$ 的元素，并将它们置为 $0$。但禁止同时选择相邻的元素。

无法进行操作的一方判负。

假设双方都采用最优策略，判断哪一方会获胜。

一共有 $T$ 组测试数据，请你分别求解每一组的胜者。

## 输入格式

输入从标准输入读入，格式如下：

> $T$  
> $\text{case}_1$  
> $\text{case}_2$  
> $\vdots$  
> $\text{case}_T$

每组数据格式如下：

> $N\ A_1\ A_2\ \cdots\ A_N$

## 输出格式

输出 $T$ 行。第 $i$ 行输出当双方都采用最优策略时，第 $i$ 组的胜者。若 Alice 获胜，输出 `Alice`；若 Bob 获胜，输出 `Bob`。

## 样例

### 样例输入 #1

```text
3
5
1 0 1 0 1
2
1 1
14
1 1 1 0 1 1 1 1 0 1 1 1 1 1
```

### 样例输出 #1

```text
Alice
Bob
Alice
```

## 提示

### 样例解释 1

第一组测试数据中，Alice 可以在第一回合中选择第 $1$、$3$、$5$ 个元素，它们全部为 $1$，并将其全部置为 $0$。

此时 Bob 已无法进行任何操作，因此 Alice 获胜。

第二组测试数据，Alice 首次操作只能选择其中之一。

### 数据范围

- $1 \le T \le 10^5$
- $1 \le N \le 2\times 10^5$
- $A_i = 0$ 或 $1$
- 所有测试数据中 $N$ 的总和不超过 $2\times 10^5$。
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：题解：AT_arc225_b [ARC225B] Independent Nim

- 作者：zhangjizhi_zako（UID 723989）
- 发布时间：2026-07-24 11:43
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/35e34w27

简单博弈论。

---

从最简单的情况开始。

对于全 $0$ 的局面，先手必败。

考虑有很多个不相邻的 $1$。明显的，先手可以全取完以获得胜利。

考虑只有一个长度为 $2$ 的连续 $1$ 段。（比如 $00011000$。）

容易发现先手必败。

那如果有很多个长度为 $2$ 的连续 $1$ 段呢？（比如 $0011001100$。）

容易发现，无论先手怎么去，后手要么重新将其变成有很多个相邻的 $1$ 的局面，要么将其变成只有两个相邻的 $1$，要么取完。

那如果再加入一些互不相邻的 $1$ 呢？

明显，先手可以全取完从而让后手变成上述局面导致必败。

那如果有 $3$ 个，$4$ 个，甚至 $114514$ 个连续的 $1$ 呢？

无论如何，都可以将其化为很多个两个相邻的 $1$。

下面给出长度为 $3,4,5$ 的转化成若干长度为 $2$ 的连续 $1$ 段的方法：

$111\to110$

$1111\to 0110$

$11111\to 11011$

发现更往上的都可以通过这三种情况拼接而得。

故先手可以操作局面，使后手进入**有很多个长度为 $2$ 的连续 $1$ 段**的局面从而必败。

总结：当序列全为 $0$ 或**有很多个长度为 $2$ 的连续 $1$ 段**时后手胜，否则先手胜。

:::success[Code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e6+10;
int n,t,a,tot,ans,fl;
signed main()
{
	cin>>t;
	while(t--)
	{
		cin>>n;
		ans=tot=fl=0;
		for(int i=1;i<=n+1;i++)
		{
			if(i<=n) cin>>a;
			else a=0;
			if(a==0)
			{
				if(tot==1) fl=1;
				tot=0;
			}
			else tot++;
			ans=max(ans,tot);
		}
		if((ans==2&&!fl)||!ans) cout<<"Bob\n";
		else cout<<"Alice\n";
	}
	return 0;
}
```
:::

---

### 题解 2：题解：AT_arc225_b [ARC225B] Independent Nim

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-07-24 18:32
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9rqr5uor

我好颓废，我好菜呜呜。

---

首先以 $\texttt 0$ 为分割线把序列断开显然是可以的，然后用长度作为特征描述每一段显然也是可以的，那么现在就变成了有若干堆石头，每步操作可以选出若干堆石头同时进行操作，每步操作形如，将一堆石头分成 $k$ 堆，要求剩余石头的总量 $x\in\{k-1,k,k+1\}$。

显然大小为 $1$ 的堆直接取空了，大小为 $2$ 的堆只能转化成大小为 $1$ 的堆。

考虑到如果你对大小为 $2$ 的堆进行操作那和没有操作是一样的，所以可以先把所有大小为 $2$ 的堆给扔了。

观察操作，你发现，$3$ 可以通过删头变成 $2$，$4$ 可以通过删头尾变成 $2$，$5$ 可以通过断中间变成两个 $2$，$6$ 可以断开头变成 $5$ 然后当 $5$ 处理显然不冲突……

用上述构造归纳一下就可以发现所有超过 $2$ 的堆都可以通过一步操作变成若干个 $2$。

对于 $1$ 的顺手删空就好了。

所以我们发现对于非初始全是 $2$ 的局面，我们一定可以扔给对手一个初始全是 $2$ 的局面。

直接判就做完了，时间复杂度 $O(n)$。

```cpp
inline void solve(){
    vector<int>ve;
    int n;
    cin>>n;
    int sum=0;
    for(int i=1;i<=n;i++){
        cin>>a[i];
        if(a[i])sum++;
        else if(sum)ve.push_back(sum),sum=0;
    }
    if(sum)ve.push_back(sum);
    for(int i:ve){
        if(i!=2){
            cout<<"Alice\n";
            return;
        }
    }
    cout<<"Bob\n";
}
//「秘密基地除了能激发少年情怀──我听说，有时也会陷入炽热的争夺战。这里是否就该采行少年风格的做法，扔泥巴球与毛毛虫应战呢。」
```

---

### 题解 3：题解：AT_arc225_b [ARC225B] Independent Nim

- 作者：wyyinput（UID 1077933）
- 发布时间：2026-07-22 08:12
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/fgt208jt

:::warning[此题解为交互式题解]{open}
:::

观察一下样例，发现第一组和第三组都很一般，且都是 `Alice` 赢，而第二组样例比较特殊，是 `Bob` 赢。不难猜测 `Bob` 只有在非常特殊的序列才能获胜。

接下来，你可以选择你认为正确的猜测展开。~~（如果你认为都不正确，那很完蛋了）~~

:::info[猜测一：只要序列全为 `1`，`Bob` 必胜]
显然是错的。
:::

:::info[猜测二：只要序列中只有一段 `1`，`Bob` 胜]
考虑反例：`111`，`Alice` 将第一个 `1` 修改为 `0`，给 `Bob` 留下 `011` 的局面，`Alice` 胜。
:::

:::info[猜测三：只要序列中只有一段 `1` 且 `1` 的数量为偶数，则 `Bob` 胜]
考虑反例：`1111`，`Alice` 将第一个 `1` 和第四个 `1` 修改为 `0`，给 `Bob` 留下 `0110` 的局面，`Alice` 胜。
:::

:::info[猜测四：只要序列中所有 `1` 连续段的长度为 $2$，`Bob` 必胜]
结论正确，接下来考虑证明。

- 如果序列中所有 `1` 连续段的长度为 $2$，则每次操作最多只能在一个连续段选一个 `1`，且不同段之间是没有关联的。如果 `Alice` 删了某些段的一个 `1`，`Bob` 可以删这些段的另一个 `1`，然后又是这种类型的子问题，最终一定是 `Bob` 删完。

- 如果**不是**序列中所有 `1` 连续段的长度为 $2$，则 `Alice` 必然可以通过一次操作将序列转化为上面的情况，因此 `Alice` 必胜。因为段之间至少有一个 `0` 间隔，删数是不会互相影响的，而对于任意长度的 `1` 连续段都可以删成若干个长度为 $2$ 的 `1` 连续段。比如，第三组样例 `1 1 1 0 1 1 1 1 0 1 1 1 1 1` 可以通过一次操作变为 `1 1 0 0 0 1 1 0 0 1 1 0 1 1`。

贴[代码](https://atcoder.jp/contests/arc225/submissions/77675757)：

```cpp
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned ll
#define pii pair<int,int>
#define pli pair<ll,int>
#define pil pair<int,ll>
#define pll pair<ll,ll>
#define fi first
#define se second
#define gtc getchar
#define ptc putchar
#define pb push_back
#define scnaf scanf
#define prtinf printf
#define pritnf printf
#define retrun return
#define lc p<<1
#define rc p<<1|1
#define yesno(a) a?puts("Yes"):puts("No")
using namespace std;
const int N=2e5+5;
int T;
int n;
int a[N];
void solve(){
	scanf("%d",&n);
	int cnt=0;
	vector<int> v;
	for(int i=1;i<=n;i++){
		scanf("%d",a+i);
		if(a[i]){
			++cnt;
		}else if(cnt){
			v.emplace_back(cnt);
			cnt=0;
		}
	}
	if(cnt){
		v.emplace_back(cnt);
	}
	for(int i:v){
		if(i!=2){
			puts("Alice");
			return;
		}
	}
	puts("Bob");
	return;
}
int main(){
	scanf("%d",&T);
	while(T--){
		solve();
	}
	return 0;
}
```
:::

:::info[猜测五：只有样例二才是 `Bob` 胜，其余情况都是 `Alice` 胜]
考虑 `11011`，无论 `Alice` 如何操作，`Bob` 都能赢。
:::

---

### 题解 4：题解：AT_arc225_b [ARC225B] Independent Nim

- 作者：Jian_ak5ac_simple（UID 1343796）
- 发布时间：2026-07-27 13:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7fixebbs

十分简单的第二题，先定义一段表示多个连续的 $1$，我们可以充分发挥人类注意力，注意到如果所有的段的长度都为 $2$，那么先手必败，因为不能取两个连续的 $1$，所以后手永远可以取先手取的 $1$ 所在段的另一个 $1$。

先在再思考一下，可以发现任意长度的段都可以分为多个长度 $2$ 的段，所以如果原本就是多个长度为 $2$ 的段，则先手必败，否则先手必胜。

```cpp
#include<bits/stdc++.h>
#include<cmath>
#define fr(i,a,b) for(int i=(a);i<=(b);i++)
#define rf(i,a,b) for(int i=(a);i>=(b);i--)
#define ll long long
#define pb push_back
#define mk make_pair
using namespace std;
const int N = 2e5+2;
int t,n;
int a[N];
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>t;
	while(t--){
		cin>>n;
		fr(i,1,n)cin>>a[i];
		int ans = 0,len = 0;
		fr(i,1,n){
			if(a[i]==1)len++;
			else{
				if(len!=0&&len!=2)ans = 1;
				len = 0; 
			}
		}
		if(len!=0&&len!=2)ans = 1; 
		if(ans==1)cout<<"Alice\n";
		else cout<<"Bob\n";
	}
	return 0;
}


```

---

### 题解 5：AT_arc225_b 题解

- 作者：shiziyu111（UID 615607）
- 发布时间：2026-07-20 11:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lg7suey6

不难发现我们可以把整个数组分为几个极长连续 $1$ 子段，其中每个子段均互不影响，因此我们从子段处分开考虑。

不难发现假如只有一个长度为 $1$ 或 $2$ 的子段的话，是很好得出结果的（前面为 Alice 胜，后者为 Bob 胜），因此我们考虑对此进行扩展。

## 只有长度为 $2$ 的子段

此时，Bob 就可以采用镜像策略，Alice 选了哪些长度为 $2$ 的子段的话，那么 Bob 可以选择同样的子段，例如，Alice 选择了这些 $1$：


![](https://cdn.luogu.com.cn/upload/image_hosting/nfnyg3rb.png)

那么 Bob 就可以选：


![](https://cdn.luogu.com.cn/upload/image_hosting/azqivmfg.png)


于是这样又回到了最初的样子。

因此，Bob 必胜。

## 有长度为 $1$ 的子段时

这时候，Alice 只需将所有长度为 $1$ 的子段消掉，那么就会变为上一种情况，而且攻守之势异也，于是乎 Alice 必胜。
## 有 $\geq 3$ 的子段时

此时假如 Alice 能把这些子段拆分为长度仅为 $2$ 的子段，那么 Alice 仅需顺便把长度为 $1$ 的子段消去，即可转化为第一种情况，那么，我们仅需证明 Alice 一定能分出来即可。

略作分讨，设长度为 $len$。

### $len\bmod 3=0$

此时我们这样构造：

![](https://cdn.luogu.com.cn/upload/image_hosting/4ubxwm3i.png)
### $len\bmod 3=1$

此时我们这样构造：

![](https://cdn.luogu.com.cn/upload/image_hosting/dtk2xlr0.png)
### $len\bmod 3=2$

此时我们这样构造：

![](https://cdn.luogu.com.cn/upload/image_hosting/b4tf6aev.png)

因此，无论如何，Alice 都能够拆分出长度仅为 $2$ 的子段，Alice 必胜。

所以，我们就得到了一个荒诞的结论：**Bob 必胜当且仅当所有极长 $1$ 子段的长度均为 $2$，否则 Alice 必胜**。

于是我们就可以愉快的 AC 了。
# Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5;
int a[N];
void solve()
{
	int n;
	scanf("%lld",&n);
	int cnt=0;
	vector<int> v;
	v.clear();
	for(int i=1;i<=n;i++)
	{
		scanf("%lld",&a[i]);
		if(a[i]==1)
		{
			cnt++;
		}
		else if(cnt!=0)
		{
			v.push_back(cnt);
			cnt=0;
		}
	}
    if(cnt!=0)
	{
		v.push_back(cnt);
		cnt=0;
	}
	for(int i=0;i<v.size();i++)
	{
		if(v[i]>2||v[i]==1)
		{
			printf("Alice\n");
			return;
		}
	}
	printf("Bob\n");
}
signed main()
{
	int T;
	scanf("%lld",&T);
	while(T--)
	{
		solve();
	}
	return 0;
}

```

---

### 题解 6：题解：AT_arc225_b [ARC225B] Independent Nim

- 作者：yedalong（UID 1237680）
- 发布时间：2026-07-25 12:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/u0qax2bi

显然地，我们一开始需要根据连续情况将所有的 $1$ 分组，接下来我们分情况讨论。  
举个例子，当数据为：
```
14
1 1 1 0 1 1 1 1 0 1 1 1 1 1
```
我们可以将其分为有一个大小为 $3$ 的块，有一个大小为 $4$ 的块，还有一个大小为 $5$ 的块。  
这样的话两人的操作就可以看作是切割一些连通块。

我们先考虑一种无解情况，如果全部都是大小为 $2$ 的块的话，我们发现，Alice 每次拿完后，Bob 只需要把 Alice 拿完后产生的大小为 $1$ 的块全部拿走就可以获胜。  
对于剩下的情况，如果场上有 $1$，Alice 全部拿走，没有的话随便拿点控制连通块大小使 Bob 无法一局让当前局面变成全部都是 $2$，这样操作下来，Alice 必胜。

:::success[code]
代码直接判断初始时是否全部都是 $2$ 即可，记得特判全是 $0$ 的特殊情况，代码写得有点丑。
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
int T,n,a[200005],f1;
bool f2,flag;
int main(){
	cin>>T;
	while(T--){
		cin>>n,f1=f2=flag=0;
		for(int i = 1;i<=n;i++) cin>>a[i],flag|=a[i];
		if(!flag){
			cout<<"Bob\n";
			continue;
		}
		flag=0;
		int sum=0;
		a[n+1]=0;
		for(int i = 1;i<=n+1;i++){
			if(a[i]==0){
				if(sum==2) f1++;
				else if(sum) f2=1;
				if(sum>2) flag=1;
				sum=0;
			}
			else sum++;
		}
		if(flag||(f1&&f2)||!f1) cout<<"Alice\n";
		else cout<<"Bob\n";
	}
	return 0;
}

---

### 题解 7：题解：AT_arc225_b [ARC225B] Independent Nim

- 作者：Shellchen（UID 935896）
- 发布时间：2026-07-22 14:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ig2jyo1w

没打，看同学打的时候花了 5min 口胡出来了。

首先注意到，如果所有 $1$ 连续段的长度均为 $2$，则后手必胜，采取对称策略即可。具体地，对手删掉了一个段中的一个，他一定是删不掉另一个的，你删掉另一个即可。

接下来，我们会发现，如果不是所有连续段长度为 $2$，则一定可以一次操作变成所有连续段长度为 $2$。

下面证明。对于每个连续段，设其长度为 $x$：

- 如果 $x=1$：直接删掉。
- 如果 $x=2$：无视。不是所有段都这样所以没问题。
- 如果 $x>2$ 且 $x\bmod 3=0$ 或 $1$：删掉第一个，之后每三个删一个。
- 如果 $x>2$ 且 $x\bmod 3=2$：删掉第三个，之后每三个删一个。

容易看出这样操作之后一定满足所有连续段的长度为 $2$。

下面是 $x=7,8,9$ 时的例子：
```plain
1111111
0110110
11111111
11011011
111111111
011011011
```
因此判断是否所有连续段长度为 $2$ 即可。

复杂度 $O(n)$。代码实现较为简单，~~而且我也没写代码~~，就不放了。

---

### 题解 8：【ARC#225】B题题解

- 作者：flywen（UID 939027）
- 发布时间：2026-07-20 13:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tjdqd7lc

纯糖，目前见到 ARC 最简单的博弈论。

**结论**：Bob 必胜当且仅当所有 `1` 的连续段长度均为 $2$。

归纳法易证。首先，只有一个连续段长度为 $2$，Bob 必胜是显然的。假设现在有 $2$ 个连续段长度为 $2$，Alice 无论如何操作，Bob 都有办法使局面变成 $0$ 或 $1$ 个连续段，且长度均为 $2$。故所有 `1` 的连续段长度均为 $2$ 时，Alice 无论如何操作，下一轮她面对的局面一定能是更少的 `1` 连续段，且长度均为 $2$。

反之，若有一些连续段长度不为 $2$，Alice 可以将它们全部切成若干长度为 $2$ 的连续段，使得 Bob 必败。

记得判连续段长度不为 $0$......

时间复杂度 $O(n)$。

```cpp
int n=in(),flag=0,len=0;
for(int i=1;i<=n;++i){
    int x=in();
    if(x==1)++len;
    else{
        flag|=(len!=2&&len!=0);
        len=0;
    }
}
flag|=(len!=2&&len!=0);
if(flag)printf("Yes\n");
else printf("No\n");

//我们又见面了，小鬼魂。
//我一般看虫很准。虽然那时我就猜到了真相，但我还是低估了你。

//你已经见识过王国边界之外的事物。你的韧性是出自两个虚空。

//难怪你能到达这世界的中心。到了这里，你就应该明白为了维护它所做出的牺牲。

//如果你知道真相之后，仍然想为圣巢的永恒做出贡献，就去寻找那灰烬中的坟墓吧。它会把一个标记给予你这样的生物。
```

---

### 题解 9：ARC225B

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-07-27 14:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ckghpm1f

结论：所有 $1$ 构成的极长连续段（下文称**连续段**）的长度均为 $2$ 时，后手必胜，否则先手必胜。

证明如下：

+ 当每个连续段的长度均为 $2$ 时：

  先手显然只能把若干个（至少 $1$ 个）连续段的长度变为 $1$，不能删除连续段。有以下情况：

  1. 若先手把所有连续段长度都变为 $1$：后手直接将所有数变为 $0$ 即可。

  2. 若先手把一部分连续段长度变为 $1$：后手把所有长度为 $1$ 的连续段变为 $0$，仍然剩下若干个长度为 $2$ 的连续段，且数量更少。这样操作下去，一定会得到情况 $1$。
 
+ 当存在连续段长度不为 $2$ 时：

  先手将所有长度为 $1$ 的连续段删掉。

  先手将长度 $\ge 3$ 的连续段变为若干长度为 $2$ 的连续段。具体地，设 $x$ 为连续段的长度。

  + 当 $x \bmod 3=1$：将连续段的第 $1,4,7,\cdots$ 个数变为 $0$。
  + 否则：将连续段的第 $3,6,9,\cdots$ 个数变为 $0$。

  先手操作后，所有连续段的长度均为 $2$，此时先手必胜。


根据这个结论模拟即可。

代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;
int T,n,f,a[3000000];
int main(){
	cin>>T;
	while(T--){
		cin>>n;
		for(int i=1;i<=n;i++) cin>>a[i];
		f=1;
		for(int i=1;i<=n;i++) if(a[i]==1&&(i==n||a[i+1]==0))
			f&=(i>=2&&a[i]==1&&a[i-1]==1&&(i==2||a[i-2]==0));
		cout<<(f?"Bob":"Alice")<<endl;
	}
	return 0;
}
```

---

### 题解 10：题解：[ARC225B]Independant Nim

- 作者：Kyleshao（UID 758513）
- 发布时间：2026-07-20 15:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/25qro15u

# 题解：[ARC225B]Independant Nim
## 写在前面
这是笔者第一次手切博弈论题，写题解纪念一下。
## 题意
Alice 和 Bob 在玩变体 [Nim 游戏](http://baike.baidu.com/item/Nim%E6%B8%B8%E6%88%8F/6737105)，有 $N$ 个元素，$1$ 表示有 $1$ 个石子，$0$ 表示没有石子。每次取不连续的任意多个石子，谁先取不了谁就输。
## 题解
首先，~~根据题目标题~~，注意到这是一道博弈论的题。

接下来证明几个结论。

:::info[结论一]
如果一个人拿到单独的一个 $1$，那么这个人必胜。

证明显然。
:::
:::info[结论二]
如果一个人拿到单独的连续两个 $1$，那么这个人必败。

证明：如果这个人拿左边的 $1$，下一个人遇到的局面中，因为结论一，必胜，反之依然，由于连续，又不能全拿，为了不立刻输，也不能全不拿。
:::
:::info[结论三]
对于每个连续的 $1$ 的块单独看，如果单独拿到任意一个这样的局面必胜，那么拿到这个局面的人全局必胜。

证明：假设这个人为 A，对于每一这样的块，只要存在必胜局面，那么 A 可以从这个必胜局面开始按必胜策略拿，因为只要不连续就随便拿，所以 A 可以拿完所有必胜子局面的必胜策略，那么 A 的对手 B 会拿到本来会对 A 造成必败的块，那么这个块现在对于 B 必败，而因为对于那些 A 必胜的块，由于 A 用了必胜策略，那么 B 拿到的也是必败的，接下来，因为对于必胜局面，A 一定先拿完，所以最后对于 B 来说会只剩下一个必败局面，那么 B 就必败，A 也就赢了。
:::
:::info[结论四]
对于一个连续 $1$ 的块，只要它的长度不是 $2$，那么拿到它的人必胜。
证明：对于长度为 $1$ 的块，根据结论一，得出必胜。

考虑长度大于等于 $3$ 的块。

如果它的长度模 $3$ 余 $1$ 或 $0$，那么它先拿一个，隔两个后再拿，这样会给对方多个连续 $2$ 的块，根据结论二和结论三，这样必胜。

如果它的长度模 $3$ 余 $2$，那么它先隔两个，再拿一个然后再隔，这样也会给对方多个连续 $2$ 的块，根据结论二和结论三，这样必胜。
:::
那么，我们根据结论三和结论四，因为 Alice 先手，得出只要初始局面中有任意一个连续 $2$ 个 $1$ 的块，那么 Alice 必胜，否则 Bob 必胜。

我们可以写出代码。

:::info[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
int a[200005];
int n;
bool check()
{
	bool ok=true;
	int cnt=0;
	for (int i=1;i<=n;i++)
	{
		if (a[i]==1)
		{
			cnt++;
		}
		if (a[i]==0)
		{
			if (cnt!=0 && cnt!=2)
			{
				ok=false;
			}
			cnt=0;
		}
	}
	if (cnt!=0 && cnt!=2)
	{
		ok=false;
	}
	if (ok)	return false;
	return true;
}
int main()
{
	int t;
	cin>>t;
	while (t--)
	{
		cin>>n;
		for (int i=1;i<=n;i++)	cin>>a[i];
		if (check())	cout<<"Alice"<<endl;
		else	cout<<"Bob"<<endl;
	}
}
```
## 写在后面
请注意，这道题代码实现中有许多细节，可参考我的代码。

制作不易，求管理员大大通过。

---

### 题解 11：arc225b 题解

- 作者：anke2017（UID 1076971）
- 发布时间：2026-07-19 21:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yorq13g0

容易发现相互不相邻的 $1$ 的连续段是独立的。于是我们令 $dp_n$ 表示如果只有一个长为 $n$ 的连续段，先手必胜还是必败（必胜为 $1$，必败为 $0$）。

首先考虑如果求出了每一堆的 $dp$ 值，胜败是咋样的。

:::info[结论]
如果有至少一堆先手必胜的石头（有一个 $1$），先手必胜；否则先手必败。

证明：

0. 如果没有石头了，显然先手必败。
1. 如果所有石头堆都是先手必败，不论先手如何进行操作，都只是把一些先手必败的转为先手必胜的，此时后手只需要再把它们操作回必败的即可。
2. 如果至少一堆先手必胜，先手只需要操作它们，使得它们变成先手必败即可。此时规约为前面的情况。
:::

容易发现 $dp_1=1$，$dp_2=0$，$dp_3=1$（先手移走第一个石子）。

然后多手玩几个……

:::info[手玩结果]
$dp_4=1$（移走第一个和最后一个石子后转为 $dp_2$）
$dp_5=1$（**移走中间的石子后转为两堆 $2$ 个石子，此时后手无论怎么移走石子，先手只要把后手移走后剩下的单独的石子移走即可获胜，这也是结论的一个应用（因为 $dp_2=0$）**）
$dp_6=1$（移走第一个和第四个）
$dp_7=1$（移走第一个、第四个、第七个）

……
:::

考虑一般的结论。我们通过上面的手摸，容易发现石头至少三块的时候，先手可以将石头堆变成若干个两块的石头堆，于是先手必胜。所以我们可以得到结论：

:::success[结论]
$dp_n=1-[n==2]-[n==0]$，也即除了零块和两块石头的情况之外，先手必胜。
:::

套用第一个结论即可解决此题。

:::success[[代码](https://atcoder.jp/contests/arc225/submissions/77675847)]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int a[201010];
int dp[201010];
//一：显然
//二：先手炸了
//三堆：(),1,2
//四堆：(),1,2,()
//五堆：1,2,(),1,2
//六堆：1,2,(),1,2,()
//七堆：(),1,2,(),1,2,()
//八堆呢？1,2,(),1,2,(),1,2，然后后手
//怎么说先试一发，要没 perf 了
//
signed main(){
	ios::sync_with_stdio(false);cin.tie(0);
	int t;cin>>t;
	while(t--){
		int n;cin>>n;
		int cnt=0;
		bool flg=0;
		for(int i=1;i<=n;i++){
			cin>>a[i];
			if(a[i]==1)cnt++;
			else{
				if(cnt&&cnt!=2)flg=1;
				cnt=0;
			}
		}
		if((cnt&&cnt!=2)||flg){
			cout<<"Alice\n";
		}
		else cout<<"Bob\n";
	}
	return 0;
}
//轻松绷住
//3,4,5:Alice
//2:Bob
//1,1,1:Alice
//如果有一堆石头先手必胜，就先手胜
```
:::

---

### 题解 12：AT_arc225_b Independent Nim 题解

- 作者：Timmylyx（UID 750943）
- 发布时间：2026-07-20 23:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yo95tesf

:::warning[闲话]
这道题吃罚时了。
:::

:::info[题目信息]
算法：博弈论

kenkooo难度：$1112$

通过人数：$1137$ / $1552$
:::

:::success[Hint1]
操作相当于把一个 $1$ 的连通块分割为两个，我们可以先求出每一个连通块的大小。
:::

:::success[Hint2]
思考小学数学学过的一种常见的后手胜利博弈策略。
:::

:::success[Hint3]
Hint2 提到的博弈策略就是后手模仿先手进行操作。

思考什么情况下后手能够保证模仿先手进行操作。
:::

:::success[Hint4]
在每个联通块大小都为 $2$ 的情况下。
:::

:::success[Hint5]
思考先手如何操作能够使得后手陷入全 $2$ 状态。
:::

:::success[题解]
我们发现，如果先手不在全 $2$ 状态下，一定能够将当前状态转换为全 $2$ 状态。

先手依次考虑每一个连通块，策略如下：

- 当前连通块大小为 $1$——直接删除当前联通块。
- 当前连通块大小为 $2$——不操作。
- 当前联通块大小是 $3k(k\ge 1)$ 每三个 $1$ 删除其中第一个 $1$。
- 当前联通块大小是 $3k+1(k\ge 1)$ 每三个 $1$ 删除其中第一个 $1$，最后删除最后一个 $1$。
- 当前联通块大小是 $3k+2(k\ge 1)$ 每三个 $1$ 删除其中第三个 $1$，最后留下剩下的两个 $1$。

由于一定有一个连通块大小不是 $2$，所以第一步先手一定操作了。

模仿策略就是后手删除先手删除掉一个 $1$ 后剩下的长度为 $1$ 的连通块。
:::

:::info[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
int sg[200010];
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	int t; cin>>t;
	while (t--){
		int n; cin>>n;
		int pre=0,ans=0;
		for (int i=1; i<=n; i++){
			int x; cin>>x;
			if (x==0){
				if (i-pre-1!=2&&i-pre-1!=0) ans=1;
				pre=i;
			}
		}
		if (n-pre!=2&&n-pre!=0) ans=1;
		cout<<(ans?"Alice":"Bob")<<"\n";
	}
} 
```
:::

---

### 题解 13：题解：【ARC225】B - Independent Nim

- 作者：Jason_wzc（UID 1639813）
- 发布时间：2026-07-20 17:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ukpc6o0d

# 题解：ARC225 - B

题面：[Independent Nim](https://atcoder.jp/contests/arc225/tasks/arc225_b)。

## 解题思路

Alice 为先手。游戏规则为在每次操作可以选择 $A$ 中一个或多个值为 $1$ 的元素，并将其变为 $0$，但不能同时选择相邻的两个元素。

首先可以很容易发现一个特殊情况：连续段的长度全为 $2$ 时，无论 Alice 选了哪些 $1$，Bob 只需要在 Alice 选过的段中把剩下的 $1$ 选走即可，因此此时 Alice 必败。

而对于其它情况，Alice 可以通过向 Bob 制造必败态（即连续段的长度全为 $2$）使 Bob 必败，此时 Alice 必胜。

综上，若初始时连续段的长度全为 $2$，则输出 Bob，否则输出 Alice。

### 对于 Alice 如何制造必败态的分析

令一个连续段的长度为 $L$，则可以分为以下四种情况：

1. $L = 1$：Alice 选走即可，对于此段，Bob 必败；

2. $L = 2$：不动，此时 $L$ 值仍为 $2$，为 Bob 制造必败态；

3. $L \leq 3$：

   - $L = 3n (n \in \N^+)$：此时选走所有的第 $3k$ 个 $1$ 即可，剩下的构成必败态；

   - $L = 3n + 1 (n \in \N^+)$：此时选走所有的第 $3k + 1$ 个 $1$ 即可，剩下的构成必败态；

   - $L = 3n + 2 (n \in \N^+)$：此时选走所有的第 $3k$ 个 $1$ 即可，剩下的构成必败态。

## 代码实现

```cpp line-numbers
#include <iostream>
#include <vector>
#include <algorithm>
#include <array>
#include <atcoder/all>
#define endl '\n'
using namespace std;
typedef long long ll;

int main(int argc, char* argv[]) {
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr); cout.tie(nullptr);

    int times;
    cin >> times;
    while (times--) {
        int n; cin >> n;
        bool fg = true; int cnt = 0;
        for (int i = 0; i < n; i++) {
            int x; cin >> x;
            if (x == 1) {
                cnt++; continue;
            }
            if (cnt > 0) {
                fg &= (cnt == 2);
                cnt = 0;
            }
        }
        fg &= (cnt == 0 || cnt == 2);
        cout << (fg ? "Bob" : "Alice") << endl;
    }
    return 0;
}
```

---

### 题解 14：题解：AT_arc225_b [ARC225B] Independent Nim

- 作者：returnzheng（UID 789682）
- 发布时间：2026-07-22 14:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/a0ui8c5q

考虑到如果出现长度为 $1$ 的连续 $1$，那么轮到的人就可以只对这一个数进行操作，如果另一个人能赢了，那么前者就可以反悔然后除了原本操作的再加上另一个人进行的操作，于是发现出现这种情况时是先手必胜的。

然后长度为 $2$ 的不会有人敢去动它，因为一个人没法在一次操作中对连续两个 $1$ 进行操作，只要进行操作就会使另一个人进入必胜状态。

进一步推算，发现所有更长的序列都可以通过一次操作变成一大堆连续两个 $1$。

于是只要开始时 Alice 看到存在单独一个 $1$ 或有长度大于 $2$ 的连续 $1$，Alice 就可以直接获胜或让 Bob 被迫对连续两个 $1$ 进行操作，所以除非初始状态中只有连续两个的 $1$，否则 Alice 必胜。

代码直接看有没有长度不为 $2$ 的连续 $1$ 即可。

:::success[code]
```cpp
#include <bits/stdc++.h>
using namespace std;
int a[210000];
int main(){
	cin.tie(0);
	cout.tie(0);
	ios::sync_with_stdio(false);
	int t;
	cin >> t;
	while (t--){
		int n;
		cin >> n;
		for (int i = 1; i <= n; i++){
			cin >> a[i];
		}
		int l = 0;
		string ans = "Bob\n";
		for (int i = 1; i <= n; i++){
			if (a[i] == 1){
				l++;
			}
			else{
				if (l != 2 && l != 0){
					ans = "Alice\n";
					l = 0;
					break;
				}
				l = 0;
			}
		}
		if (l != 2 && l != 0){
			ans = "Alice\n";
		}
		cout << ans;
	}
	return 0;
}
```
:::

---

