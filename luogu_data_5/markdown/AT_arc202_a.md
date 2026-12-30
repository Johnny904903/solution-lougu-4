# AT_arc202_a [ARC202A] Merge and Increment

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc202_a

## 题目描述

满足以下条件的整数序列被称作**好的序列**。

- 可以通过执行以下**合并操作**零次或更多次使得序列长度变为 $1$。
  - 选择一个相邻元素相同的位置。令 $x$ 为这两个元素的值。删除这两个元素并在它们的位置上插入一个 $x+1$。\
  比如，如果我们对 $(1,3,3,5)$ 的第二个和第三个位置进行操作，序列将会变为 $(1,4,5)$。

有一个长度为 $N$ 的整数序列 $A=(A_1,A_2,\cdots,A_N)$。

你可以执行以下**插入操作**零次或更多次。

- 选择任意整数 $x$。在 $A$ 的任意位置（可能是开头或结尾）插入一个 $x$。

求最少要执行多少次插入操作能使 $A$ 成为好的序列。在本题数据范围下的任意 $N$ 和 $A$ 都能通过有限次插入操作变为好的序列。

多组数据。

## 输入格式

第一行一个整数 $T(1\le T\le 2\times 10^5)$，表示数据组数。

对于每组数据，第一行一个整数 $N(1\le N\le 2\times 10^5)$。

第二行 $N$ 个整数 $A_1,A_2,\cdots,A_N(1\le A_i\le 10^9)$。

保证单个测试点中 $N$ 的和不超过 $2\times 10^5$。

## 输出格式

对于每组数据，输出一行一个整数表示使 $A$ 成为好的序列需要的最小操作次数。

## 样例

### 样例输入 #1

```text
4
3
4 2 2
1
1
5
1 3 5 4 2
10
766294630 440423914 59187620 725560241 585990757 965580536 623321126 550925214 122410709 549392045
```

### 样例输出 #1

```text
1
0
6
1889132222
```

## 提示

**样例解释**

对于第一组数据，通过在 $A$ 的末尾插入一个 $3$ 得到的序列 $(4,2,2,3)$ 是好序列，因为它的长度可以通过如下步骤的合并操作减为 $1$。

- 删除第二个位置和第三个位置的元素 $2$ 并插入一个 $2+1=3$。序列变为 $(4,3,3)$。
- 删除第二个位置和第三个位置的元素 $3$ 并插入一个 $3+1=4$。序列变为 $(4,4)$。
- 删除第一个位置和第二个位置的元素 $4$ 并插入一个 $4+1=5$。序列变为 $(5)$。

不可能用少于一次插入操作使得 $A$ 变成好的序列，故答案为 $1$。

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：AT_arc202_a [ARC202A] Merge and Increment

- 作者：ccccdssad（UID 1406826）
- 发布时间：2025-07-21 08:54
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/ndh3utb6

## 题意简述：  
给定一个序列，可以进行以下两种操作：  
- 当有两个连续相同数字时，可以将其合并为一个数字，并将其加一。  
- 在任意位置插入一个任意数字。

最后输出最少要插入几个数字能使序列长度变为一。  
## 解法说明：
如果有两个数连续相同的数，可以证明直接合并一定是不劣的。对于一般情况来说，先考虑第一个数应该如何合并。明显可以发现一定会与第二个数合并。当第一个数比第二个数小时是简单的，只需要将第一个数不断增加直到将两个数合并即可，否则，第二个数将会有两种选择，向右边合并或者是向左边合并，我们就可以先把这几个数存起来。然后再可以考虑第三个数，跟前一个数相同，假设第二个数比第三个数大那就可以先把第三个数存起来，看看后面还是否有更优的合并方法，否则，就可以判断第二个数最优的合并方法是与第三个数还是第一个数合并了。如果到了最后都还没有找到比之前更优的方案，那就将存起来的数直接合并即可。

然后就是如何实现上述过程的问题了。每次存储下来的数字实际上是单调递减的，每次合并一定是优先合并这些数字中的最小值，所以就可以维护一个从栈底到栈顶严格单调递减的单调栈（前面已经说过相同两个数先合并一定是不劣的）。从左往右遍历，每次遍历依次弹出小于等于 $x$ 的元素，判断跟哪边合并，并把对应的数增加，累加答案，再压入栈中。最后，再把栈中的元素依次弹出，并累加答案。最后将答案输出即可。

每次输入一个数都只会有一个数进栈，时间复杂度 $O(n)$。

```cpp
#include <bits/stdc++.h>
#define int long long
const int N = 2e5 + 7;
using namespace std;
int n,ans, sta[N], top;

void solve()
{
    ans = 0,top=0;
    cin >> n;
    sta[++top] = LONG_LONG_MAX;
    for (int i = 1, x; i <= n; i++)
    {
        cin >> x;
        while (x >= sta[top])
        {
            if (x >= sta[top - 1])
            {
                ans += sta[top - 1] - sta[top];
                int k = sta[top - 1] + 1;
                top -= 2;
                while (k == sta[top])
                    top--, ++k;
                sta[++top] = k;
            }
            else
            {
                ans += x - sta[top];
                top--, x++;
                while (x == sta[top])
                    top--, ++x;
                break;
            }
        }
        sta[++top] = x;
    }
    while(sta[top-1]!=LONG_LONG_MAX) //弹栈并累加答案
    {
    	ans+=sta[top-1]-sta[top];
    	int x=sta[--top]+1;
    	top--;
    	while (x == sta[top])
            top--, ++x;
        sta[++top]=x;
	}
    cout<<ans<<'\n';
}

signed main()
{
    ios::sync_with_stdio(0),cin.tie(0);
    int t;
    cin >> t;
    while (t--) solve();
}
 
```

---

### 题解 2：题解：AT_arc202_a [ARC202A] Merge and Increment

- 作者：LTTXiaochuan（UID 1391256）
- 发布时间：2025-07-21 11:19
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/nlsfxabq

**题目大意**：定义“合并”操作：将相邻且相等的两个数合并为一个比原来大 $1$ 的数。允许“插入”操作，即在任意一个位置插入任意一个数，求至少插入多少次可以将序列合并为 $1$ 个数。



基本思路：单调栈 + 贪心。



**首先把能合并的都合并了**，这是显然的（？）。

**从左向右检查序列，维护一个单调栈**。为什么维护单调栈，而不是“每过来一个数就立马合并”呢？如果每有一个数就合并，后面如果有更小的数，就会浪费，需要再花大价钱把它拉高。所以我们维护一个从大到小的单调栈，如果后面有更大的数，那么没有办法，就算有更小的在后面也会被这个更大的“阻挡”，我们只能先合并掉这个更大的。所以这里其实就是维护单调栈，等到最后再把栈里剩下的数从右到左合并一次就好了。

那要怎么合并呢？是先合并栈里的还是栈外的呢？**栈顶要和谁合并，取决于谁更小，肯定是尽量跟小的数合并**。所以我们需要比较栈顶的下一个数和当前数的大小，取小的合并。当然，如果相等，和谁合并都一样，

另外，不要忘记了我们的前提：把能合并的都合并了。在进行上述操作的过程中，栈中可能会出现相等的数还未被合并（注意，只可能出现在栈顶和栈顶的下一个数），所以**每次操作完我们需要检查栈顶**，确保完全合并。



示例代码：

```c++
#include <bits/stdc++.h>
using namespace std;

const int N=2e5+10;

typedef long long ll;

int n;
int a[N];

int top;
int st[N];

ll solve()
{
    top=0;  //清空栈
    ll res=0;
    for(int i=1; i<=n; i++)
    {
        while(top && st[top]<=a[i]) //只剩一个数，只能合并栈外
            if(top==1) res+=a[i]-st[top--],a[i]++;
            else                    //选择合并方向
                if(st[top-1]>a[i]) res+=a[i]-st[top--],a[i]++;
                else res+=st[top-1]-st[top--],st[top]++;

        while(top>1 && st[top]==st[top-1]) st[top-1]++,top--;
        st[++top]=a[i];
    }
    while(top>1) res+=st[top-1]-st[top--],st[top]++;
    return res;
}

int main()
{
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);

    int T;
    cin>>T;
    while(T--)
    {
        cin>>n;
        for(int i=1; i<=n; i++) cin>>a[i];
        cout<<solve()<<"\n";
    }

    return 0;
}
```

---

### 题解 3：题解：AT_arc202_a [ARC202A] Merge and Increment

- 作者：Qfaiser（UID 1112689）
- 发布时间：2026-09-25 11:48
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ekj6bzkq

## solution

贪心，单调栈。

题意：给定序列，可合并相邻两个 $x$ 为一个 $x+1$，求最少插入多少个数使序列可合并成一个数。

若序列单调，从小到大合并即可。

把几个单调段拼在一起，交界处会形成谷，对于谷应先从谷底向矮边合，再向高边合。

简单证一下：对于谷 $a,b,c$ 且 $c>a>b$，往 $a$ 侧合的代价 $a-b+c-(a+1)=c-b+1\le$ 往 $b$ 侧合的代价 $c-b+c-a$。

用递减单调栈维护，若当前元素不小于栈顶，会形成谷，否则入栈。

把谷处理完，就剩下单调栈里的单调序列，也就做完了。

## code

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int T, n, s[200005];
void sol () {
	cin >> n; s[0]=2e9; 
	int tp=0, ans=0;
	for (int i=1, x; i<=n; ++i) {
		cin >> x;
		while (tp&&s[tp]<=x)
			if (s[tp-1]>x) ans+=x-s[tp--], x++;
			else ans+=s[tp-1]-s[tp], s[--tp]++;
		while (tp>1&&s[tp]==s[tp-1]) s[--tp]++;
		s[++tp]=x;
	}
	while (tp>1) ans+=s[tp-1]-s[tp], s[--tp]++;
	cout << ans << '\n';
}
signed main () {
	for (cin >> T; T--; sol());
	return 0;
}
```

---

### 题解 4：题解：AT_arc202_a [ARC202A] Merge and Increment

- 作者：Louis_lxy（UID 1203411）
- 发布时间：2025-07-21 15:24
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/uc0rh5po

首先 $A$ 的值一直在增加，于是从小往大处理，场上先写了 $O(n\log^2n)$ 的暴力做法，被卡 T 了 qwq。然后 9:00 我们下课，回去就没有电脑，于是没有打出来正常做法。

考虑我们如何操作，一种简单的想法是丢进堆里面每次取出最小的（如果有多个就随便取一个），然后用链表维护左右的值，如果能并就并，否则不断插入直到它能跟左右的某一个并在一起。这就可以做到 $O(n\log n)$ 了。

于是注意到，如果存在一个谷，我们一定会让它并向某一边，然后，对于左边的两个位置，如果是上升的，那么一定将他们并在一起，于是我们发现，如果我们处理到 $i$ 位置，仍然留下的都一定是单调下降的，否则左边一定会有上升或者有谷，当然，这是建立在有相同的你也一起并在一起。具体实现你可以递归也可以直接合并，直接合并有点细节。

于是就做完了，如果按照 $O(n\log n)$ 来做就是绿题，如果是 $O(n)$ 就大概是蓝吧。

```cpp
// Problem: CF2123E MEX Count
// Contest: Luogu
// URL: https://www.luogu.com.cn/problem/CF2123E
// Memory Limit: 250 MB
// Time Limit: 3000 ms
// 
// Powered by CP Editor (https://cpeditor.org)

#include <bits/stdc++.h>
#define int long long
using namespace std;

const int N = 2e5 + 10;
int t, n, a[N], top, stk[N], res;

void insert(int x) {
	while (top && stk[top] <= x) {
		if (top > 1 && stk[top - 1] <= x) {
			int a = stk[top], b, c;
			--top, b = stk[top], --top, c = b + 1, res += b - a;
			if (c < stk[top]) stk[++top] = c;
			else insert(c);
		} else {
			int a = stk[top], c;
			--top, c = x + 1, res += x - a;
			if (c < stk[top]) stk[++top] = c;
			else insert(c);
			return;
		}
	}
	stk[++top] = x;
}

signed main() {
	ios::sync_with_stdio(0), cin.tie(0);
	cin >> t;
	while (t--) {
		cin >> n;
		top = res = 0;
		for (int i = 1; i <= n; ++i) cin >> a[i], insert(a[i]);
		while (top > 1) {
			int t = stk[top - 1];
			res += stk[top - 1] - stk[top], top -= 2, insert(t + 1);
		}
		cout << res << '\n';
	}
	return 0;
}
```

---

### 题解 5：题解：AT_arc202_a [ARC202A] Merge and Increment

- 作者：masterhuang（UID 365021）
- 发布时间：2025-07-22 23:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0uvzdxb3

## A (Merge and Increment)

### 题意

对于一个序列，定义一次操作为：消除相邻两个 $=x$ 的数，在同一位置插入 $x+1$。

若一个序列能通过若干次操作长度变为 $1$，则称其是**好的**。

给定一个长度为 $n$ 的序列 $a$，求最少往 $a$ 中插入几个数使得其变成**好的**。其中插入可以往任意位置插入任意数。

$1\le n\le 2\times 10^5,a_i\in [1,10^9]$

### 题解

个人做法是猜结论贪心。

我最开始猜了一个：每次选择当前最小值（若多个选最前），找到其左右两侧最小的，把这两个数合并更新，就是 $(x,y)\to \max(x,y)+1$。

但是这个结论有点小问题：比如 `1 1 1 1 1 2` 的时候，先合并成 `2 2 1 2`，然后第三个 $1$ 可能和左边的 $2$ 合并，就坠机了。

这启发我们每次先抬升 $(x,y)\to (\max(x,y),\max(x,y))$，然后再从左到右继续抬升 $(x,x)\to x+1$，这样就是对的了。

> 注：这东西和官方题解的结论是本质相同的，可以仔细想想。

用 **对顶堆** 和 **链表** 维护即可，复杂度 $O(n\log n)$。

[$\bf{record}$](https://atcoder.jp/contests/arc202/submissions/67796532)

---

### 题解 6：题解：AT_arc202_a [ARC202A] Merge and Increment

- 作者：WaterM（UID 943083）
- 发布时间：2025-12-31 21:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/10oi63a9

显然的贪心是，先处理出来值相同的连续段，然后按照值域从小到大处理。对于一个连续段，把他的长度变成除以二向上取整，答案变量加上它模二（也就是，如果原来长度是奇数就需要一个插入一个数垫一下）。

然后维护这个事情可以用一个堆和链表维护。链表干的事情是，合并值相同的连续段。堆干的事情是取出值最小的连续段。

然后每次连续段的长度是会减半的，所以每种最多操作 $O(\log V)$ 次。特殊地，连续段长度为 $1$ 就 $O(1)$ 特判合并。

最终的复杂度是 $O(n\log n\log V)$。

---

### 题解 7：AT_arc202_a 题解

- 作者：wangzeqin2008（UID 676839）
- 发布时间：2025-08-29 13:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ucok4o6s

## 题面

定义“好的序列”为：    
可以通过执行“合并操作”零次或更多次使得序列长度变为 $1$。    

合并操作：    
选择一个相邻元素相同的位置。令 $x$ 为这两个元素的值。删除这两个元素并在它们的位置上插入一个 $x+1$。
   
有一个长度为 $n$ 的整数序列 $a_{1\sim n}$。    
可以在 $a$ 的任意位置插入任意数。

求最少要执行多少次插入操作能使 $a$ 成为好的序列。

$\sum n\le 2\times 10^5$

## 题解

如果出现 $\{a \ b \ c\}$ 并且 $b$ 是其中最小的数，那么肯定需要通过添加数来将 $b$ 往两侧中的一侧合并过去。

每次合并两个较小的数显然比合并较大的数更优。

合并到哪一侧，取决于 $a$ 和 $c$ 哪个数小。

基于以上贪心思路，可以从 $1$ 扫到 $n$，维护当前剩下的数是哪些。    
这些剩下的数一定是单调递减的，因为如果有后面 $>$ 前面的，一定就要把这两个数合并。    

也就是说维护的是一个单调栈。

考虑怎么维护这些数。

每次遇到 $a_i$，如果 $a_i<$ 栈顶，那么直接入栈就行。    
此时无法确定最优决策，先存下来。

如果 $a_i\ge $ 栈顶，说明要合并当前栈顶。    

需要考虑合并的方向，是要往前合并还是往后合并。    
判断一下即可。

最后每次加入元素的时候都要判断栈顶的元素是否又能合并。

$O(n)$

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;

#define x first
#define y second

typedef long long ll;
typedef pair<int,int> PII;

int read() {
	int n=0,f=1;
	char ch=getchar();
	while(ch<'0' || ch>'9') {
		if(ch=='-') f=-1;
		ch=getchar();
	}
	while(ch>='0' && ch<='9') {
		n=(n<<1)+(n<<3)+ch-'0';
		ch=getchar();
	}
	return f==1?n:-n;
}

void write(ll x) {
	if(x<0) {
		putchar('-');
		x=-x;
	}
	if(x>9) write(x/10);
	putchar((x%10)+'0');
}

//========================================================//

const int N=2e5+7;

int n;
ll a[N];

int stk[N];
int hh,tt;

//========================================================//

void input() {
	n=read();
	for(int i=1;i<=n;i++) 
		a[i]=read();
}

void work() {
	hh=0,tt=-1;
	ll ans=0;
	for(int i=1;i<=n;i++) {
		while(hh<=tt && a[stk[tt]]<=a[i]) {
			if(hh<tt && a[stk[tt-1]]<=a[i]) 
				ans+=a[stk[tt-1]]-a[stk[tt]],a[stk[tt-1]]++,tt--;
			else
				ans+=a[i]-a[stk[tt]],a[i]++,tt--;
		}
		while(hh<tt && a[stk[tt]]==a[stk[tt-1]]) a[stk[tt-1]]++,tt--;
		stk[++tt]=i;
		while(hh<tt && a[stk[tt]]==a[stk[tt-1]]) a[stk[tt-1]]++,tt--;
	}
	while(hh<tt) ans+=a[stk[tt-1]]-a[stk[tt]],a[stk[tt-1]]++,tt--;
	write(ans),putchar('\n');
}

int main() {
	int T=read();
	while(T--) {
		input();
		work();
	}
	return 0;
}

```

---

### 题解 8：题解：AT_arc202_a [ARC202A] Merge and Increment

- 作者：I_Want_AK_IOI（UID 762333）
- 发布时间：2025-07-24 16:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vnw7lmab

不是很诈骗啊，直接贪就好了啊，边界有点多啊，出题人不给强样例没有树脂啊。

抽象一下题意：两个元素 $x$ 和 $y$ 合并花费 $|x-y|$，生成一个 $1+\max\{x,y\}$。

考虑维护一个单调降的栈，每次加入一个元素，就把栈顶元素不断于栈顶底下的一个元素或者这个新元素合并（选较小的合并，如果大小相同就选前者），直到栈顶大于当前元素。最后把这个元素压入栈。如果维护得不仔细，会出现栈中有相同元素导致 WA。最后记得从栈顶依次合并完最后的栈。

为什么这个是对的？

不妨想象栈底有一个无穷大，如果加入的元素是大的，也就是说，当前的序列出现了一个盆地，盆地一定是会合并上来的，而后面的元素于合并盆地到至少当前元素的大小是无关的。至于为什么要先找小的合并，因为合并之后会比被合并到的元素还大一，因为最后总是要合并的，所以这样做是不列的。为什么相等的时候先合并栈顶底下的元素？考虑 `[2 1] <new=2> 2` 即可，先合并栈顶底下的元素一定不劣。

---

